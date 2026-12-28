"""Isolated, bounded Step 0.6 Esselunga displayable-detail experiment.

The default path is a deterministic synthetic replay.  Live mode is manually
gated, GET-only, single-threaded, robots-first, and limited to the five product
codes retained by the audited Step 0.1 evidence.  This is research code, not a
production connector or a supported-API client.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import socket
import sys
import time
from dataclasses import dataclass, field
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from typing import Any, Callable, Iterable, Mapping, Protocol
from urllib import error, parse, request


PARSER_VERSION = "esselunga-displayable-detail-followup/0.1.0"
MANIFEST_VERSION = 1
RUN_VERSION = 1
USER_AGENT = "FoodManagerPersonalResearch/0.1"
LIVE_GATE = "FOOD_MANAGER_RUN_LIVE_ESSELUNGA"
LIVE_GATE_VALUE = "1"
MAX_REQUESTS = 10
MIN_INTERVAL_SECONDS = 2.0
MAX_RESPONSE_BYTES = 5_000_000
ONLINE_HOST = "spesaonline.esselunga.it"
BASE_URL = f"https://{ONLINE_HOST}"
ROBOTS_URL = f"{BASE_URL}/robots.txt"
DETAIL_PATH_PREFIX = "/commerce/resources/displayable/detail/code/"
FIXED_CODES = ("101004", "101007", "101008", "101009", "101010")
STOP_STATUSES = frozenset({401, 403, 429})
SOURCE_RESULTS = frozenset(
    {
        "CONNECTOR_CANDIDATE",
        "PARTIAL_PUBLIC_ONLY",
        "BLOCKED_BY_CONTEXT",
        "NOT_FEASIBLE",
    }
)
ONLINE_SCOPES = frozenset({"online_generic", "online_area", "unknown_online"})
EMPTY_SHA256 = hashlib.sha256(b"").hexdigest()
REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
EXPECTED_OUTPUT_ROOT = REPOSITORY_ROOT / ".local" / "esselunga-step-00-06-01"
RETAINED_MANIFESTS = (
    (
        ".local/esselunga-step-00-01-01/manifest.json",
        "C708A12276EE125C91FCE5FA1DAD9EC79A07ADEBF44C673D9EA975FE8B5D91D3",
    ),
    (
        ".local/esselunga-step-00-01-02/manifest.json",
        "FF96D1328B53A871C4BB124222221CC53CD60F2D7CEAB6DF544F6991F0C8B3B4",
    ),
)

NAME_FIELDS = ("name", "productName", "displayName", "title", "description")
ID_FIELDS = ("code", "productCode", "productId", "productID", "id", "sku")
DIRECT_PRICE_FIELDS = (
    "currentPrice",
    "current_price",
    "sellingPrice",
    "salePrice",
    "priceValue",
)
PRICE_CONTAINER_FIELDS = ("price", "prices", "offer", "offers")
CURRENCY_FIELDS = ("currency", "priceCurrency", "currencyCode")


class ProbeError(RuntimeError):
    """Base exception for a validation, evidence, or transport failure."""


class ValidationError(ProbeError):
    """Input or parsed data violates the frozen experiment contract."""


class StopRun(ProbeError):
    """A mandatory stop condition ended the invocation."""


class TransportError(ProbeError):
    """The HTTP transport failed without a usable response."""


class RedirectError(ValidationError):
    """A redirect is outside the narrowly permitted redirect policy."""

    def __init__(self, reason: str) -> None:
        super().__init__(reason)
        self.reason = reason


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def format_utc(value: datetime) -> str:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValidationError("timestamp must be timezone-aware")
    if value.utcoffset().total_seconds() != 0:
        raise ValidationError("timestamp must be UTC")
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def parse_utc(value: str) -> datetime:
    normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
    try:
        parsed = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise ValidationError("invalid UTC timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValidationError("timestamp must include a UTC offset")
    if parsed.utcoffset().total_seconds() != 0:
        raise ValidationError("timestamp must be UTC")
    return parsed.astimezone(timezone.utc)


def detail_url(code: str) -> str:
    if code not in FIXED_CODES:
        raise ValidationError("product code is not in the fixed retained set")
    return f"{BASE_URL}{DETAIL_PATH_PREFIX}{code}"


def sanitize_url(url: str) -> str:
    try:
        parts = parse.urlsplit(url)
        port = parts.port
    except ValueError as exc:
        raise ValidationError("malformed URL") from exc
    if parts.scheme.lower() != "https" or (parts.hostname or "").lower() != ONLINE_HOST:
        raise ValidationError("URL is not the authorized Esselunga HTTPS host")
    if parts.username or parts.password or port not in (None, 443):
        raise ValidationError("URL contains user information or a nonstandard port")
    if parts.query or parts.fragment:
        raise ValidationError("query strings and fragments are not permitted")
    path = parts.path or "/"
    return parse.urlunsplit(("https", ONLINE_HOST, path, "", ""))


def classify_path(url: str) -> str:
    path = parse.urlsplit(sanitize_url(url)).path
    if path == "/robots.txt":
        return "robots"
    if re.fullmatch(re.escape(DETAIL_PATH_PREFIX) + r"[0-9]+/?", path):
        return "displayable_detail"
    return "unauthorized"


def detail_code_from_url(url: str, *, allow_trailing_slash: bool = False) -> str:
    path = parse.urlsplit(sanitize_url(url)).path
    suffix = "/?" if allow_trailing_slash else ""
    match = re.fullmatch(re.escape(DETAIL_PATH_PREFIX) + r"([0-9]+)" + suffix, path)
    if not match or match.group(1) not in FIXED_CODES:
        raise ValidationError("URL is not one of the five permitted detail paths")
    return match.group(1)


def protected_path(url: str) -> bool:
    path = parse.urlsplit(sanitize_url(url)).path.lower()
    segments = {segment for segment in path.split("/") if segment}
    return bool(
        segments
        & {
            "account",
            "accedi",
            "auth",
            "basket",
            "cart",
            "checkout",
            "login",
            "ordine",
            "ordini",
            "payment",
            "profile",
        }
    )


def challenge_marker(body: bytes) -> str | None:
    if not body:
        return None
    text = body[:1_000_000].decode("utf-8", errors="ignore").lower()
    markers = {
        "captcha validation": "captcha_validation",
        "captcha-validation": "captcha_validation",
        "verify you are human": "human_verification",
        "verifica di non essere un robot": "human_verification",
        "cf-chl-": "cloudflare_challenge",
        "/challenge-platform/": "cloudflare_challenge",
        "access denied": "access_denied_content",
        "unusual traffic": "unusual_traffic",
    }
    for needle, label in markers.items():
        if needle in text:
            return label
    return None


def parse_decimal_price(value: Any) -> Decimal:
    if isinstance(value, bool) or value is None or isinstance(value, float):
        raise ValidationError("price must use a decimal-safe representation")
    if isinstance(value, Decimal):
        parsed_value = value
    elif isinstance(value, int):
        parsed_value = Decimal(value)
    elif isinstance(value, str):
        cleaned = value.strip().replace("\u00a0", " ")
        cleaned = re.sub(r"(?i)\bEUR\b", "", cleaned).replace("€", "").strip()
        cleaned = cleaned.split("/", 1)[0].strip()
        if not re.fullmatch(r"[+-]?[0-9][0-9., ]*", cleaned):
            raise ValidationError("malformed price")
        cleaned = cleaned.replace(" ", "")
        if "," in cleaned and "." in cleaned:
            if cleaned.rfind(",") > cleaned.rfind("."):
                cleaned = cleaned.replace(".", "").replace(",", ".")
            else:
                cleaned = cleaned.replace(",", "")
        elif "," in cleaned:
            pieces = cleaned.split(",")
            cleaned = "".join(pieces[:-1]) + "." + pieces[-1]
        elif cleaned.count(".") > 1:
            pieces = cleaned.split(".")
            cleaned = "".join(pieces[:-1]) + "." + pieces[-1]
        try:
            parsed_value = Decimal(cleaned)
        except InvalidOperation as exc:
            raise ValidationError("malformed price") from exc
    else:
        raise ValidationError("unsupported price representation")
    if not parsed_value.is_finite() or parsed_value <= 0:
        raise ValidationError("price must be finite and positive")
    return parsed_value


def optional_price(value: Any) -> Decimal | None:
    if value in (None, ""):
        return None
    return parse_decimal_price(value)


def decimal_text(value: Decimal | None) -> str | None:
    return format(value, "f") if value is not None else None


@dataclass(frozen=True)
class Candidate:
    source: str
    source_url: str
    retailer_product_id: str
    name: str
    current_price: Decimal
    currency: str
    observed_at_utc: datetime
    scope_type: str
    scope_reference: str | None
    field_provenance: Mapping[str, str]
    brand: str | None = None
    package_text: str | None = None
    unit_price: Decimal | None = None
    reference_price: Decimal | None = None
    promotion_price: Decimal | None = None
    promotion_text: str | None = None
    online_available: bool | None = None

    def __post_init__(self) -> None:
        if self.source != "esselunga":
            raise ValidationError("source must be esselunga")
        code = detail_code_from_url(self.source_url, allow_trailing_slash=True)
        if self.retailer_product_id != code or code not in FIXED_CODES:
            raise ValidationError("source identity does not match the requested fixed code")
        if not self.name.strip():
            raise ValidationError("product name is required")
        if not isinstance(self.current_price, Decimal):
            raise ValidationError("current price must be Decimal")
        parse_decimal_price(self.current_price)
        if self.currency != "EUR":
            raise ValidationError("currency must be EUR")
        format_utc(self.observed_at_utc)
        if self.scope_type not in ONLINE_SCOPES:
            raise ValidationError("an explicit online scope is required")
        for price_value in (self.unit_price, self.reference_price, self.promotion_price):
            if price_value is not None:
                if not isinstance(price_value, Decimal):
                    raise ValidationError("optional prices must be Decimal")
                parse_decimal_price(price_value)
        required = {
            "source_url",
            "retailer_product_id",
            "name",
            "current_price",
            "currency",
            "observed_at_utc",
            "scope_type",
        }
        if not required.issubset(self.field_provenance):
            raise ValidationError("required field provenance is incomplete")
        if self.online_available is not None and not isinstance(self.online_available, bool):
            raise ValidationError("availability must be explicit boolean or unknown")

    def to_dict(self) -> dict[str, Any]:
        optional = {
            "brand": self.brand,
            "package_text": self.package_text,
            "unit_price": decimal_text(self.unit_price),
            "reference_price": decimal_text(self.reference_price),
            "promotion_price": decimal_text(self.promotion_price),
            "promotion_text": self.promotion_text,
            "online_available": self.online_available,
        }
        return {
            "source": self.source,
            "source_url": sanitize_url(self.source_url),
            "retailer_product_id": self.retailer_product_id,
            "name": self.name,
            "current_price": decimal_text(self.current_price),
            "currency": self.currency,
            "observed_at_utc": format_utc(self.observed_at_utc),
            "scope_type": self.scope_type,
            "scope_reference": self.scope_reference,
            **optional,
            "field_presence": {key: value is not None for key, value in optional.items()},
            "field_provenance": dict(sorted(self.field_provenance.items())),
        }


@dataclass(frozen=True)
class Rejection:
    source_url: str
    source_key: str | None
    json_pointer: str
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_url": sanitize_url(self.source_url),
            "source_key": self.source_key,
            "json_pointer": self.json_pointer,
            "reason": self.reason,
        }


@dataclass
class ParseBatch:
    candidates: list[Candidate] = field(default_factory=list)
    rejections: list[Rejection] = field(default_factory=list)
    mappings_examined: int = 0


def _first_with_pointer(
    mapping: Mapping[str, Any], fields: Iterable[str], pointer: str
) -> tuple[Any, str | None]:
    for name in fields:
        if name in mapping:
            return mapping[name], f"{pointer}.{name}"
    return None, None


def _price_with_pointer(mapping: Mapping[str, Any], pointer: str) -> tuple[Any, str | None]:
    value, value_pointer = _first_with_pointer(mapping, DIRECT_PRICE_FIELDS, pointer)
    if value_pointer is not None:
        return value, value_pointer
    for container_name in PRICE_CONTAINER_FIELDS:
        container = mapping.get(container_name)
        if isinstance(container, Mapping):
            for field_name in ("current", "currentPrice", "value", "amount", "sellingPrice", "price"):
                if field_name in container and not isinstance(container[field_name], Mapping):
                    return container[field_name], f"{pointer}.{container_name}.{field_name}"
        elif container_name == "price" and container is not None:
            return container, f"{pointer}.price"
    return None, None


def _currency_with_pointer(mapping: Mapping[str, Any], pointer: str) -> tuple[Any, str | None]:
    value, value_pointer = _first_with_pointer(mapping, CURRENCY_FIELDS, pointer)
    if value_pointer is not None:
        return value, value_pointer
    for container_name in PRICE_CONTAINER_FIELDS:
        container = mapping.get(container_name)
        if isinstance(container, Mapping):
            value, nested_pointer = _first_with_pointer(
                container, CURRENCY_FIELDS, f"{pointer}.{container_name}"
            )
            if nested_pointer is not None:
                return value, nested_pointer
    return None, None


def _optional_nested_price(
    mapping: Mapping[str, Any], names: Iterable[str], pointer: str
) -> Decimal | None:
    value, _ = _first_with_pointer(mapping, names, pointer)
    if value in (None, ""):
        price_container = mapping.get("price")
        if isinstance(price_container, Mapping):
            value, _ = _first_with_pointer(price_container, names, f"{pointer}.price")
    return optional_price(value)


def _walk_mappings(value: Any, pointer: str = "$", depth: int = 0) -> Iterable[tuple[str, Mapping[str, Any]]]:
    if depth > 8:
        return
    if isinstance(value, Mapping):
        yield pointer, value
        for key, child in value.items():
            yield from _walk_mappings(child, f"{pointer}.{key}", depth + 1)
    elif isinstance(value, list):
        for index, child in enumerate(value[:500]):
            yield from _walk_mappings(child, f"{pointer}[{index}]", depth + 1)


def _looks_like_product(mapping: Mapping[str, Any], pointer: str) -> bool:
    has_name = any(name in mapping for name in NAME_FIELDS)
    has_identity = any(name in mapping for name in ID_FIELDS)
    price_value, price_pointer = _price_with_pointer(mapping, pointer)
    del price_value
    product_pointer = any(token in pointer.lower() for token in ("product", "displayable", "detail", "item"))
    return has_name and (has_identity or price_pointer is not None or pointer == "$" or product_pointer)


def _candidate_from_mapping(
    mapping: Mapping[str, Any],
    pointer: str,
    source_url: str,
    expected_code: str,
    observed_at: datetime,
) -> Candidate:
    source_id, id_pointer = _first_with_pointer(mapping, ID_FIELDS, pointer)
    if source_id not in (None, "") and str(source_id).strip() != expected_code:
        raise ValidationError("payload identity does not match requested product code")
    name, name_pointer = _first_with_pointer(mapping, NAME_FIELDS, pointer)
    if name is None or not str(name).strip():
        raise ValidationError("missing product name")
    current_raw, price_pointer = _price_with_pointer(mapping, pointer)
    if price_pointer is None:
        raise ValidationError("missing current price")
    current_price = parse_decimal_price(current_raw)
    currency_raw, currency_pointer = _currency_with_pointer(mapping, pointer)
    if currency_pointer is None:
        raise ValidationError("missing explicit currency")
    normalized_currency = str(currency_raw).strip().upper()
    if normalized_currency not in {"EUR", "€"}:
        raise ValidationError("non-EUR currency")

    brand_raw, brand_pointer = _first_with_pointer(mapping, ("brand", "brandName"), pointer)
    if isinstance(brand_raw, Mapping):
        brand_raw = brand_raw.get("name")
        brand_pointer = f"{brand_pointer}.name" if brand_pointer else None
    package_raw, package_pointer = _first_with_pointer(
        mapping, ("package", "packageText", "size", "format"), pointer
    )
    availability_raw, availability_pointer = _first_with_pointer(
        mapping, ("availableOnline", "onlineAvailable", "availability"), pointer
    )
    availability: bool | None
    if isinstance(availability_raw, bool):
        availability = availability_raw
    elif isinstance(availability_raw, str):
        lowered = availability_raw.strip().lower()
        if lowered in {"true", "available", "orderable", "in_stock", "instock"} or "instock" in lowered:
            availability = True
        elif lowered in {"false", "unavailable", "out_of_stock", "outofstock"} or "outofstock" in lowered:
            availability = False
        else:
            availability = None
    else:
        availability = None

    provenance = {
        "source_url": "request.sanitized_url",
        "retailer_product_id": id_pointer or "request.path.product_code",
        "name": name_pointer or pointer,
        "current_price": price_pointer,
        "currency": currency_pointer,
        "observed_at_utc": "request.observed_at_utc",
        "scope_type": "run_context.unknown_online_no_location",
    }
    optional_provenance = {
        "brand": brand_pointer,
        "package_text": package_pointer,
        "online_available": availability_pointer,
    }
    provenance.update({key: value for key, value in optional_provenance.items() if value})

    return Candidate(
        source="esselunga",
        source_url=source_url,
        retailer_product_id=expected_code,
        name=str(name).strip(),
        current_price=current_price,
        currency="EUR",
        observed_at_utc=observed_at,
        scope_type="unknown_online",
        scope_reference=None,
        field_provenance=provenance,
        brand=str(brand_raw).strip() if brand_raw not in (None, "") else None,
        package_text=str(package_raw).strip() if package_raw not in (None, "") else None,
        unit_price=_optional_nested_price(mapping, ("unitPrice", "unit_price"), pointer),
        reference_price=_optional_nested_price(
            mapping, ("referencePrice", "reference_price", "oldPrice"), pointer
        ),
        promotion_price=_optional_nested_price(
            mapping, ("promotionPrice", "promotion_price"), pointer
        ),
        promotion_text=(
            str(mapping.get("promotionText")).strip()
            if mapping.get("promotionText") not in (None, "")
            else None
        ),
        online_available=availability,
    )


def parse_structured_detail(
    payload: Any,
    source_url: str,
    expected_code: str,
    observed_at: datetime,
) -> ParseBatch:
    if not isinstance(payload, (Mapping, list)):
        raise ValidationError("structured response root must be an object or array")
    batch = ParseBatch()
    seen: set[str] = set()
    for pointer, mapping in _walk_mappings(payload):
        if not _looks_like_product(mapping, pointer):
            continue
        batch.mappings_examined += 1
        source_id, _ = _first_with_pointer(mapping, ID_FIELDS, pointer)
        try:
            candidate = _candidate_from_mapping(
                mapping, pointer, source_url, expected_code, observed_at
            )
        except ValidationError as exc:
            batch.rejections.append(
                Rejection(
                    source_url,
                    str(source_id).strip() if source_id not in (None, "") else expected_code,
                    pointer,
                    str(exc),
                )
            )
            continue
        identity = f"{candidate.retailer_product_id}|{sanitize_url(candidate.source_url)}"
        if identity in seen:
            batch.rejections.append(
                Rejection(source_url, candidate.retailer_product_id, pointer, "duplicate candidate")
            )
            continue
        seen.add(identity)
        batch.candidates.append(candidate)
    return batch


@dataclass(frozen=True)
class HttpResponse:
    status: int
    body: bytes
    headers: Mapping[str, str] = field(default_factory=dict)
    truncated: bool = False


class Transport(Protocol):
    def get(self, url: str, user_agent: str) -> HttpResponse:
        ...


class NoRedirectHandler(request.HTTPRedirectHandler):
    def redirect_request(
        self,
        req: request.Request,
        fp: Any,
        code: int,
        msg: str,
        headers: Mapping[str, str],
        newurl: str,
    ) -> None:
        return None


class UrllibTransport:
    def __init__(self, timeout_seconds: float = 20.0) -> None:
        self.timeout_seconds = timeout_seconds
        self.opener = request.build_opener(NoRedirectHandler())

    def get(self, url: str, user_agent: str) -> HttpResponse:
        req = request.Request(
            sanitize_url(url),
            method="GET",
            headers={
                "User-Agent": user_agent,
                "Accept": "application/json,text/plain;q=0.5,*/*;q=0.1",
            },
        )
        try:
            with self.opener.open(req, timeout=self.timeout_seconds) as response:
                body = response.read(MAX_RESPONSE_BYTES + 1)
                return HttpResponse(
                    int(response.status),
                    body[:MAX_RESPONSE_BYTES],
                    {"Content-Type": response.headers.get("Content-Type", "")},
                    len(body) > MAX_RESPONSE_BYTES,
                )
        except error.HTTPError as exc:
            body = exc.read(MAX_RESPONSE_BYTES + 1)
            return HttpResponse(
                int(exc.code),
                body[:MAX_RESPONSE_BYTES],
                {
                    "Content-Type": exc.headers.get("Content-Type", ""),
                    "Location": exc.headers.get("Location", ""),
                },
                len(body) > MAX_RESPONSE_BYTES,
            )
        except (error.URLError, TimeoutError, socket.timeout, OSError) as exc:
            raise TransportError(type(exc).__name__) from exc


@dataclass
class RequestRecord:
    request_number: int
    observed_at_utc: str
    method: str
    sanitized_url: str
    path_class: str
    product_code: str | None
    request_origin: str
    status: int | None
    content_type: str | None
    byte_count: int
    redirect_class: str
    cache_replay_status: str
    payload_sha256: str
    parser_version: str
    response_class: str
    stop_reason: str | None
    body_truncated: bool

    def to_dict(self) -> dict[str, Any]:
        return self.__dict__.copy()


class EvidenceWriter:
    def __init__(self, root: Path) -> None:
        self.root = root
        self.responses = root / "responses"
        self.responses.mkdir(parents=True, exist_ok=True)

    def write_body(self, number: int, path_class: str, body: bytes) -> None:
        safe_class = re.sub(r"[^a-z0-9_-]", "_", path_class.lower())
        (self.responses / f"{number:02d}-{safe_class}.body").write_bytes(body)

    def write_json(self, name: str, value: Any) -> None:
        (self.root / name).write_text(
            json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )


class RobotsRules:
    """Robots matcher with a deliberate exact-product-token policy.

    A-008 is closed by not accepting any partial product-token match.  The
    case-insensitive exact token wins; otherwise the wildcard group applies.
    Consequently generic or shorter tokens such as ``food`` and
    ``foodmanager`` cannot suppress wildcard policy.
    """

    agent_policy = "case_insensitive_exact_product_token_only"

    def __init__(self, robots_url: str, body: bytes) -> None:
        self.robots_url = sanitize_url(robots_url)
        self.text = body.decode("utf-8", errors="replace")
        self.groups = self._parse_groups(self.text)

    @staticmethod
    def _parse_groups(text: str) -> list[tuple[list[str], list[tuple[str, str]]]]:
        groups: list[tuple[list[str], list[tuple[str, str]]]] = []
        agents: list[str] = []
        rules: list[tuple[str, str]] = []
        for original in text.splitlines():
            line = original.split("#", 1)[0].strip()
            if not line or ":" not in line:
                continue
            field_name, value = (part.strip() for part in line.split(":", 1))
            lowered = field_name.lower()
            if lowered == "user-agent":
                if rules:
                    groups.append((agents, rules))
                    agents, rules = [], []
                agents.append(value.lower())
            elif lowered in {"allow", "disallow"} and agents:
                rules.append((lowered, value))
        if agents or rules:
            groups.append((agents, rules))
        return groups

    @staticmethod
    def _rule_matches(pattern: str, path: str) -> bool:
        if not pattern:
            return False
        end_anchored = pattern.endswith("$")
        if end_anchored:
            pattern = pattern[:-1]
        expression = "^" + re.escape(pattern).replace(r"\*", ".*")
        if end_anchored:
            expression += "$"
        return re.search(expression, path) is not None

    def _selected_groups(self) -> tuple[str, list[tuple[list[str], list[tuple[str, str]]]]]:
        product_token = USER_AGENT.split("/", 1)[0].lower()
        exact = [group for group in self.groups if product_token in group[0]]
        if exact:
            return product_token, exact
        wildcard = [group for group in self.groups if "*" in group[0]]
        return "*", wildcard

    def allows(self, url: str) -> bool:
        path = parse.urlsplit(sanitize_url(url)).path or "/"
        _, selected = self._selected_groups()
        matching: list[tuple[int, bool]] = []
        for _, rules in selected:
            for directive, pattern in rules:
                if self._rule_matches(pattern, path):
                    specificity = len(pattern.replace("*", "").rstrip("$"))
                    matching.append((specificity, directive == "allow"))
        if not matching:
            return True
        longest = max(specificity for specificity, _ in matching)
        return any(allowed for specificity, allowed in matching if specificity == longest)

    def summary(self, body_sha256: str) -> dict[str, Any]:
        selected_token, selected = self._selected_groups()
        return {
            "body_sha256": body_sha256,
            "group_count": len(self.groups),
            "rule_count": sum(len(rules) for _, rules in self.groups),
            "selected_group_count": len(selected),
            "selected_agent_token": selected_token,
            "agent_matching_policy": self.agent_policy,
            "a_008_policy": (
                "Only a case-insensitive exact product token is specific; every proper "
                "prefix, including food, falls back to wildcard."
            ),
        }


class ProbeSession:
    def __init__(
        self,
        transport: Transport,
        writer: EvidenceWriter,
        max_requests: int,
        sleeper: Callable[[float], None] = time.sleep,
        monotonic: Callable[[], float] = time.monotonic,
        clock: Callable[[], datetime] = utc_now,
    ) -> None:
        if not 1 <= max_requests <= MAX_REQUESTS:
            raise ValidationError(f"max_requests must be between 1 and {MAX_REQUESTS}")
        self.transport = transport
        self.writer = writer
        self.max_requests = max_requests
        self.sleeper = sleeper
        self.monotonic = monotonic
        self.clock = clock
        self.records: list[RequestRecord] = []
        self.policy_decisions: list[dict[str, Any]] = []
        self.robots: RobotsRules | None = None
        self.stop_reason: str | None = None
        self.last_request_started: float | None = None
        self.transmitted_urls: set[str] = set()

    @property
    def request_count(self) -> int:
        return len(self.records)

    def _stop(self, reason: str) -> None:
        if self.stop_reason is None:
            self.stop_reason = reason

    def stop_after_last(self, reason: str, response_class: str) -> None:
        if self.records:
            self.records[-1].stop_reason = reason
            self.records[-1].response_class = response_class
        self._stop(reason)

    def set_last_response_class(self, response_class: str) -> None:
        if not self.records:
            raise ValidationError("no request record exists")
        self.records[-1].response_class = response_class

    def _wait(self) -> None:
        if self.last_request_started is not None:
            elapsed = self.monotonic() - self.last_request_started
            delay = max(0.0, MIN_INTERVAL_SECONDS - elapsed)
            if delay:
                self.sleeper(delay)

    def _policy_check(self, url: str) -> None:
        sanitized = sanitize_url(url)
        if self.robots is None:
            self._stop("robots_not_loaded")
            raise StopRun(self.stop_reason)
        allowed = self.robots.allows(sanitized)
        self.policy_decisions.append(
            {
                "observed_at_utc": format_utc(self.clock()),
                "method": "GET",
                "sanitized_url": sanitized,
                "path_class": classify_path(sanitized),
                "allowed": allowed,
                "reason": "robots_allow" if allowed else "robots_disallow",
            }
        )
        if not allowed:
            self._stop("robots_disallow")
            raise StopRun(self.stop_reason)

    def _permitted_redirect(self, current_url: str, location: str, product_code: str | None) -> str:
        if not location:
            raise RedirectError("abnormal_redirect")
        joined = parse.urljoin(current_url, location)
        try:
            raw_parts = parse.urlsplit(joined)
            raw_port = raw_parts.port
        except ValueError as exc:
            raise RedirectError("abnormal_redirect") from exc
        if (
            raw_parts.scheme.lower() != "https"
            or (raw_parts.hostname or "").lower() != ONLINE_HOST
            or raw_parts.username
            or raw_parts.password
            or raw_port not in (None, 443)
        ):
            raise RedirectError("redirect_outside_allowed_host")
        if raw_parts.query or raw_parts.fragment:
            raise RedirectError("abnormal_redirect")
        try:
            target = sanitize_url(joined)
        except ValidationError as exc:
            raise RedirectError("abnormal_redirect") from exc
        if protected_path(target):
            raise StopRun("protected_redirect")
        if product_code is None:
            if parse.urlsplit(target).path not in {"/robots.txt", "/robots.txt/"}:
                raise RedirectError("abnormal_redirect")
        else:
            try:
                redirected_code = detail_code_from_url(target, allow_trailing_slash=True)
            except ValidationError as exc:
                raise RedirectError("abnormal_redirect") from exc
            if redirected_code != product_code:
                raise RedirectError("abnormal_redirect")
        if target in self.transmitted_urls:
            raise RedirectError("abnormal_redirect")
        return target

    def fetch(
        self,
        url: str,
        *,
        path_class: str,
        product_code: str | None,
        robots_request: bool = False,
        request_origin: str = "direct",
    ) -> HttpResponse:
        if self.stop_reason:
            raise StopRun(self.stop_reason)
        sanitized = sanitize_url(url)
        if robots_request:
            if classify_path(sanitized) != "robots":
                raise ValidationError("the robots request must target /robots.txt")
        else:
            actual_code = detail_code_from_url(sanitized, allow_trailing_slash=True)
            if actual_code != product_code:
                raise ValidationError("detail request/code mismatch")
            self._policy_check(sanitized)
        if self.request_count >= self.max_requests:
            self._stop("request_budget_exhausted")
            raise StopRun(self.stop_reason)
        self._wait()
        observed = self.clock()
        number = self.request_count + 1
        self.last_request_started = self.monotonic()
        self.transmitted_urls.add(sanitized)
        try:
            response = self.transport.get(sanitized, USER_AGENT)
        except TransportError:
            record = RequestRecord(
                number,
                format_utc(observed),
                "GET",
                sanitized,
                path_class,
                product_code,
                request_origin,
                None,
                None,
                0,
                "none",
                "live",
                EMPTY_SHA256,
                PARSER_VERSION,
                "transport_error",
                "transport_error",
                False,
            )
            self.records.append(record)
            self.writer.write_body(number, path_class, b"")
            self._stop("transport_error")
            raise StopRun(self.stop_reason)

        content_type = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
        stop_reason: str | None = None
        response_class = "received"
        redirect_class = "none"
        redirect_target: str | None = None
        if response.status in STOP_STATUSES:
            stop_reason = f"http_{response.status}"
            response_class = "access_denied"
        elif 300 <= response.status < 400:
            try:
                redirect_target = self._permitted_redirect(
                    sanitized, response.headers.get("Location", ""), product_code
                )
            except StopRun as exc:
                stop_reason = str(exc)
                redirect_class = "protected"
                response_class = "protected_redirect"
            except RedirectError as exc:
                stop_reason = exc.reason
                redirect_class = (
                    "outside_allowed_host"
                    if exc.reason == "redirect_outside_allowed_host"
                    else "abnormal"
                )
                response_class = "abnormal_redirect"
            else:
                redirect_class = "same_host_permitted"
                response_class = "redirect"
        elif response.status != 200:
            stop_reason = f"abnormal_http_{response.status}"
            response_class = "abnormal_http"
        elif response.truncated:
            stop_reason = "response_too_large"
            response_class = "oversized_response"
        else:
            marker = challenge_marker(response.body)
            if marker:
                stop_reason = marker
                response_class = "challenge"

        record = RequestRecord(
            number,
            format_utc(observed),
            "GET",
            sanitized,
            path_class,
            product_code,
            request_origin,
            response.status,
            content_type or None,
            len(response.body),
            redirect_class,
            "live",
            hashlib.sha256(response.body).hexdigest(),
            PARSER_VERSION,
            response_class,
            stop_reason,
            response.truncated,
        )
        self.records.append(record)
        self.writer.write_body(number, path_class, response.body)
        if stop_reason:
            self._stop(stop_reason)
            raise StopRun(self.stop_reason)
        if redirect_target is not None:
            return self.fetch(
                redirect_target,
                path_class=path_class,
                product_code=product_code,
                robots_request=robots_request,
                request_origin="redirect",
            )
        return response

    def manifest(
        self,
        started: datetime,
        ended: datetime,
        termination_condition: str,
        retained_code_evidence: list[dict[str, Any]],
        robots_summary: Mapping[str, Any] | None,
    ) -> dict[str, Any]:
        return {
            "manifest_version": MANIFEST_VERSION,
            "parser_version": PARSER_VERSION,
            "mode": "live",
            "user_agent": USER_AGENT,
            "started_at_utc": format_utc(started),
            "ended_at_utc": format_utc(ended),
            "fixed_codes": list(FIXED_CODES),
            "retained_code_evidence": retained_code_evidence,
            "request_count": self.request_count,
            "requests_used": self.request_count,
            "requests_authorized": self.max_requests,
            "termination_condition": termination_condition,
            "concurrency": 1,
            "minimum_request_start_interval_seconds": MIN_INTERVAL_SECONDS,
            "stopped": self.stop_reason is not None,
            "stop_reason": self.stop_reason,
            "robots": dict(robots_summary or {}),
            "policy_decisions": self.policy_decisions,
            "requests": [record.to_dict() for record in self.records],
        }


def validate_retained_code_evidence() -> list[dict[str, Any]]:
    evidence: list[dict[str, Any]] = []
    for relative_path, expected_hash in RETAINED_MANIFESTS:
        path = REPOSITORY_ROOT / Path(relative_path)
        if not path.is_file():
            raise ValidationError(f"required retained manifest is missing: {relative_path}")
        body = path.read_bytes()
        actual_hash = hashlib.sha256(body).hexdigest().upper()
        if actual_hash != expected_hash:
            raise ValidationError(f"retained manifest hash mismatch: {relative_path}")
        try:
            manifest = json.loads(body.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValidationError(f"retained manifest is invalid JSON: {relative_path}") from exc
        requests = manifest.get("requests")
        if not isinstance(requests, list):
            raise ValidationError(f"retained manifest request ledger is missing: {relative_path}")
        codes: list[str] = []
        for row in requests:
            if not isinstance(row, Mapping) or row.get("path_class") != "product_detail":
                continue
            url = str(row.get("sanitized_url", ""))
            match = re.search(r"/prodotto/([0-9]+)/", parse.urlsplit(url).path)
            if match:
                codes.append(match.group(1))
            if len(codes) == len(FIXED_CODES):
                break
        if tuple(codes) != FIXED_CODES:
            raise ValidationError(f"retained code order mismatch: {relative_path}")
        evidence.append(
            {
                "relative_path": relative_path,
                "sha256": actual_hash,
                "first_five_product_codes": codes,
            }
        )
    return evidence


def validate_live_output_root(output_root: Path) -> Path:
    resolved = output_root.resolve()
    expected = EXPECTED_OUTPUT_ROOT.resolve()
    if resolved != expected:
        raise ValidationError("live output root must be .local/esselunga-step-00-06-01")
    if resolved.exists() and any(resolved.iterdir()):
        raise ValidationError("live evidence already exists; a second invocation is forbidden")
    return resolved


def interpret_detail_response(
    response: HttpResponse,
    source_url: str,
    expected_code: str,
    observed_at: datetime,
) -> tuple[ParseBatch, str, str | None]:
    content_type = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
    if not response.body:
        return ParseBatch(), "empty_response", "abnormal_empty_response"
    if "json" not in content_type:
        body_prefix = response.body[:512].lstrip().lower()
        response_class = "html_shell" if "html" in content_type or body_prefix.startswith(b"<") else "non_json"
        return ParseBatch(), response_class, "abnormal_content_type"
    try:
        payload = json.loads(response.body.decode("utf-8"), parse_float=Decimal)
    except (UnicodeDecodeError, json.JSONDecodeError, InvalidOperation):
        return ParseBatch(), "malformed_json", "abnormal_malformed_json"
    try:
        batch = parse_structured_detail(payload, source_url, expected_code, observed_at)
    except ValidationError:
        return ParseBatch(), "abnormal_structured_shape", "abnormal_structured_shape"
    if batch.candidates:
        return batch, "structured_price", None
    if batch.rejections:
        return batch, "structured_rejected", None
    return batch, "structured_unmapped", None


def classify_source_result(valid_count: int, context_stop: bool) -> str:
    if valid_count >= 10:
        return "CONNECTOR_CANDIDATE"
    if valid_count >= 1:
        return "PARTIAL_PUBLIC_ONLY"
    if context_stop:
        return "BLOCKED_BY_CONTEXT"
    return "NOT_FEASIBLE"


def _merge_batch(target: ParseBatch, incoming: ParseBatch, identities: set[str]) -> None:
    for candidate in incoming.candidates:
        identity = f"{candidate.retailer_product_id}|{sanitize_url(candidate.source_url)}"
        if identity in identities:
            target.rejections.append(
                Rejection(candidate.source_url, candidate.retailer_product_id, "$", "duplicate candidate across responses")
            )
        else:
            identities.add(identity)
            target.candidates.append(candidate)
    target.rejections.extend(incoming.rejections)
    target.mappings_examined += incoming.mappings_examined


def run_live(
    output_root: Path,
    max_requests: int,
    transport: Transport | None = None,
    *,
    sleeper: Callable[[float], None] = time.sleep,
    monotonic: Callable[[], float] = time.monotonic,
    clock: Callable[[], datetime] = utc_now,
) -> dict[str, Any]:
    ensure_live_gate()
    retained_evidence = validate_retained_code_evidence()
    if transport is None:
        output_root = validate_live_output_root(output_root)
    writer = EvidenceWriter(output_root)
    session = ProbeSession(
        transport or UrllibTransport(),
        writer,
        max_requests,
        sleeper=sleeper,
        monotonic=monotonic,
        clock=clock,
    )
    started = clock()
    combined = ParseBatch()
    identities: set[str] = set()
    response_observations: list[dict[str, Any]] = []
    completed_codes: list[str] = []
    robots_summary: dict[str, Any] | None = None
    termination_condition = "fixed_codes_exhausted"

    try:
        robots_response = session.fetch(
            ROBOTS_URL, path_class="robots", product_code=None, robots_request=True
        )
        robots_type = robots_response.headers.get("Content-Type", "").lower()
        if robots_response.status != 200 or "text" not in robots_type:
            session.stop_after_last("robots_unavailable_or_abnormal", "abnormal_robots")
            raise StopRun(session.stop_reason)
        session.robots = RobotsRules(ROBOTS_URL, robots_response.body)
        robots_summary = session.robots.summary(
            hashlib.sha256(robots_response.body).hexdigest().upper()
        )
        session.set_last_response_class("robots_policy")

        for code in FIXED_CODES:
            source_url = detail_url(code)
            response = session.fetch(
                source_url,
                path_class="displayable_detail",
                product_code=code,
            )
            observed_at = parse_utc(session.records[-1].observed_at_utc)
            batch, response_class, parse_stop = interpret_detail_response(
                response, session.records[-1].sanitized_url, code, observed_at
            )
            session.set_last_response_class(response_class)
            response_observations.append(
                {
                    "product_code": code,
                    "response_class": response_class,
                    "accepted_candidates": len(batch.candidates),
                    "rejected_mappings": len(batch.rejections),
                    "mappings_examined": batch.mappings_examined,
                }
            )
            _merge_batch(combined, batch, identities)
            if parse_stop:
                session.stop_after_last(parse_stop, response_class)
                raise StopRun(session.stop_reason)
            completed_codes.append(code)
    except StopRun:
        termination_condition = session.stop_reason or "stopped"

    ended = clock()
    context_stop = session.stop_reason in {
        "http_401",
        "http_403",
        "captcha_validation",
        "human_verification",
        "cloudflare_challenge",
        "access_denied_content",
        "protected_redirect",
    }
    source_result = classify_source_result(len(combined.candidates), context_stop)
    if source_result not in SOURCE_RESULTS:
        raise AssertionError("invalid source result")
    requested_codes = [
        record.product_code
        for record in session.records
        if record.path_class == "displayable_detail" and record.product_code is not None
    ]
    direct_codes_attempted = [
        record.product_code
        for record in session.records
        if record.path_class == "displayable_detail"
        and record.product_code is not None
        and record.request_origin == "direct"
    ]
    manifest = session.manifest(
        started,
        ended,
        termination_condition,
        retained_evidence,
        robots_summary,
    )
    result = {
        "run_version": RUN_VERSION,
        "parser_version": PARSER_VERSION,
        "source_result": source_result,
        "price_observed_on_sampled_surface": bool(combined.candidates),
        "absence_claim": (
            "No observed price is not proof that no public Esselunga price exists."
        ),
        "scope_types_observed": sorted({candidate.scope_type for candidate in combined.candidates}),
        "fixed_codes": list(FIXED_CODES),
        "requested_codes_in_ledger_order": requested_codes,
        "direct_codes_attempted": direct_codes_attempted,
        "completed_codes": completed_codes,
        "requests_used": session.request_count,
        "requests_authorized": max_requests,
        "termination_condition": termination_condition,
        "stop_reason": session.stop_reason,
        "valid_candidate_count": len(combined.candidates),
        "rejection_count": len(combined.rejections),
        "mappings_examined": combined.mappings_examined,
        "response_observations": response_observations,
        "retained_code_evidence": retained_evidence,
        "robots": dict(robots_summary or {}),
        "candidates": [candidate.to_dict() for candidate in combined.candidates],
        "rejections": [rejection.to_dict() for rejection in combined.rejections],
    }
    writer.write_json("manifest.json", manifest)
    writer.write_json("result.json", result)
    return {**result, "request_count": session.request_count, "output_root": str(output_root)}


SYNTHETIC_REPLAY = (
    (
        "101004",
        {
            "product": {
                "code": "101004",
                "name": "Synthetic pasta",
                "brand": "Synthetic brand",
                "packageText": "500 g",
                "price": {"current": "1,49", "currency": "EUR", "unitPrice": "2,98"},
                "availableOnline": True,
            }
        },
    ),
    (
        "101007",
        {
            "items": [
                {"code": "101007", "name": "Synthetic milk", "currentPrice": "2.10", "currency": "EUR"},
                {"code": "101007", "name": "Synthetic milk", "currentPrice": "2.10", "currency": "EUR"},
            ]
        },
    ),
    (
        "101008",
        {"product": {"code": "101008", "name": "Synthetic missing price", "currency": "EUR"}},
    ),
)


def replay_synthetic() -> dict[str, Any]:
    observed_at = parse_utc("2026-09-08T10:00:00Z")
    combined = ParseBatch()
    identities: set[str] = set()
    response_classes: list[str] = []
    for code, payload in SYNTHETIC_REPLAY:
        batch = parse_structured_detail(payload, detail_url(code), code, observed_at)
        _merge_batch(combined, batch, identities)
        response_classes.append("structured_price" if batch.candidates else "structured_rejected")
    return {
        "mode": "offline_synthetic_replay",
        "parser_version": PARSER_VERSION,
        "network_requests": 0,
        "fixed_codes": list(FIXED_CODES),
        "sample_count": len(SYNTHETIC_REPLAY),
        "accepted_count": len(combined.candidates),
        "rejected_count": len(combined.rejections),
        "accepted_ids": [candidate.retailer_product_id for candidate in combined.candidates],
        "response_classes": response_classes,
        "classification": "synthetic_replay_only_not_source_evidence",
    }


def ensure_live_gate(environ: Mapping[str, str] | None = None) -> None:
    environment = os.environ if environ is None else environ
    if environment.get(LIVE_GATE) != LIVE_GATE_VALUE:
        raise ProbeError(
            f"live mode refused: set {LIVE_GATE}={LIVE_GATE_VALUE} only for the single authorized invocation"
        )


def positive_max_requests(value: str) -> int:
    try:
        parsed_value = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if not 1 <= parsed_value <= MAX_REQUESTS:
        raise argparse.ArgumentTypeError(f"must be between 1 and {MAX_REQUESTS}")
    return parsed_value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Bounded Step 0.6 Esselunga displayable-detail experiment "
            "(unsupported research path; not a production connector)."
        )
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--offline", action="store_true", help="run deterministic synthetic replay; zero network")
    mode.add_argument("--live", action="store_true", help=f"run the gated live probe; requires {LIVE_GATE}=1")
    parser.add_argument(
        "--max-requests",
        type=positive_max_requests,
        default=MAX_REQUESTS,
        help=f"hard live request ceiling (1-{MAX_REQUESTS}; default {MAX_REQUESTS})",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        help="required live evidence root: .local/esselunga-step-00-06-01",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.offline:
        if args.output_root is not None:
            parser.error("--output-root is only valid with --live")
        print(json.dumps(replay_synthetic(), indent=2, sort_keys=True))
        return 0
    try:
        ensure_live_gate()
    except ProbeError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    if args.output_root is None:
        parser.error("--output-root is required with --live")
    try:
        result = run_live(args.output_root, args.max_requests)
    except ProbeError as exc:
        print(f"live probe failed safely: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
