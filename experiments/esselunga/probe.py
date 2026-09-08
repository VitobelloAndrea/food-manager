"""Bounded, replayable Esselunga public-web feasibility probe.

The live path is deliberately small and defensive. It is not a production
connector and does not attempt location entry, login, search, cart, checkout,
or any route rejected by the applicable robots policy.
"""

from __future__ import annotations

import argparse
import hashlib
import html
from html.parser import HTMLParser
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


PARSER_VERSION = "esselunga-spike/0.1.1"
MANIFEST_VERSION = 2
USER_AGENT = "FoodManagerPersonalResearch/0.1"
LIVE_GATE = "FOOD_MANAGER_RUN_LIVE_ESSELUNGA"
LIVE_GATE_VALUE = "1"
MAX_REQUESTS = 25
MIN_INTERVAL_SECONDS = 2.0
MAX_RESPONSE_BYTES = 5_000_000
STATIC_ASSET_REQUEST_CAP = 3
PAGE_REQUEST_CAP = 25
CANDIDATE_LIMIT = 20
ROBOTS_AGENT_MIN_PREFIX = "foodmanager"
ALLOWED_HOSTS = frozenset({"www.esselunga.it", "spesaonline.esselunga.it"})
ONLINE_HOST = "spesaonline.esselunga.it"
ROBOTS_URL = "https://spesaonline.esselunga.it/robots.txt"
LANDING_URL = "https://spesaonline.esselunga.it/"
FAQ_URL = "https://spesaonline.esselunga.it/commerce/nav/supermercato/customer-faq"
STOP_STATUSES = frozenset({401, 403, 429})
SCOPE_TYPES = frozenset(
    {"online_generic", "online_area", "unknown_online", "not_applicable"}
)
SOURCE_RESULTS = frozenset(
    {
        "CONNECTOR_CANDIDATE",
        "PARTIAL_PUBLIC_ONLY",
        "BLOCKED_BY_CONTEXT",
        "NOT_FEASIBLE",
    }
)
EMPTY_SHA256 = hashlib.sha256(b"").hexdigest()
VENDOR_LIBRARY_NAMES = frozenset(
    {"angular", "hammer", "jquery", "remodal", "slick", "swiper"}
)


class ProbeError(RuntimeError):
    """Base exception for deterministic validation or transport failures."""


class ValidationError(ProbeError):
    """A candidate violates the spike contract."""


class StopRun(ProbeError):
    """A policy, access-control, or budget condition stopped the whole run."""


class TransportError(ProbeError):
    """The live transport failed without a usable HTTP response."""


def utc_now() -> datetime:
    return datetime.now(timezone.utc)


def format_utc(value: datetime) -> str:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValidationError("timestamp must be timezone-aware")
    return value.astimezone(timezone.utc).isoformat().replace("+00:00", "Z")


def parse_utc(value: str) -> datetime:
    normalized = value[:-1] + "+00:00" if value.endswith("Z") else value
    try:
        parsed = datetime.fromisoformat(normalized)
    except ValueError as exc:
        raise ValidationError("invalid observed_at_utc") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValidationError("observed_at_utc must include a UTC offset")
    if parsed.utcoffset().total_seconds() != 0:
        raise ValidationError("observed_at_utc must be UTC")
    return parsed.astimezone(timezone.utc)


def sanitize_url(url: str) -> str:
    parts = parse.urlsplit(url)
    host = (parts.hostname or "").lower()
    if parts.scheme != "https" or host not in ALLOWED_HOSTS:
        raise ValidationError("URL is not an allowed Esselunga HTTPS resource")
    port = f":{parts.port}" if parts.port and parts.port != 443 else ""
    safe_path = parts.path or "/"
    return parse.urlunsplit(("https", host + port, safe_path, "", ""))


def classify_path(url: str) -> str:
    path = parse.urlsplit(url).path.lower()
    if path.endswith("/robots.txt") or path == "/robots.txt":
        return "robots"
    if "sitemap" in path or path.endswith(".xml"):
        return "sitemap"
    if path.endswith((".js", ".css")):
        return "static_asset"
    if any(part in path for part in ("/product", "/prodot", "/detail")):
        return "product_detail"
    if any(part in path for part in ("/category", "/categor", "/catalog")):
        return "category"
    if path in ("", "/") or "home" in path:
        return "landing"
    return "public_page"


def protected_path(url: str) -> bool:
    path = parse.urlsplit(url).path.lower()
    segments = {segment for segment in path.split("/") if segment}
    protected = {
        "account",
        "accedi",
        "basket",
        "cart",
        "checkout",
        "login",
        "ordine",
        "ordini",
        "payment",
        "profile",
    }
    return bool(segments & protected)


def challenge_marker(body: bytes, content_type: str) -> str | None:
    if not body:
        return None
    if not any(kind in content_type.lower() for kind in ("html", "json", "text")):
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
        raise ValidationError("price must be a decimal-safe string, integer, or Decimal")
    if isinstance(value, Decimal):
        result = value
    elif isinstance(value, int):
        result = Decimal(value)
    elif isinstance(value, str):
        cleaned = value.strip().replace("\u00a0", " ")
        cleaned = re.sub(r"(?i)\bEUR\b", "", cleaned).replace("€", "").strip()
        cleaned = cleaned.split("/")[0].strip()
        if not re.fullmatch(r"[+-]?[0-9][0-9., ]*", cleaned):
            raise ValidationError("malformed price")
        cleaned = cleaned.replace(" ", "")
        if "," in cleaned and "." in cleaned:
            if cleaned.rfind(",") > cleaned.rfind("."):
                cleaned = cleaned.replace(".", "").replace(",", ".")
            else:
                cleaned = cleaned.replace(",", "")
        elif "," in cleaned:
            if cleaned.count(",") > 1:
                pieces = cleaned.split(",")
                cleaned = "".join(pieces[:-1]) + "." + pieces[-1]
            else:
                cleaned = cleaned.replace(",", ".")
        elif cleaned.count(".") > 1:
            pieces = cleaned.split(".")
            cleaned = "".join(pieces[:-1]) + "." + pieces[-1]
        try:
            result = Decimal(cleaned)
        except InvalidOperation as exc:
            raise ValidationError("malformed price") from exc
    else:
        raise ValidationError("unsupported price representation")
    if not result.is_finite() or result <= 0:
        raise ValidationError("price must be finite and positive")
    return result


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
    observed_at_utc: datetime
    scope_type: str
    scope_reference: str | None
    current_price: Decimal
    currency: str
    name: str
    brand: str | None = None
    package_text: str | None = None
    unit_price: Decimal | None = None
    reference_price: Decimal | None = None
    promotion_price: Decimal | None = None
    promotion_start: str | None = None
    promotion_end: str | None = None
    promotion_text: str | None = None
    online_available: bool | None = None
    image_url: str | None = None
    ingredients_present: bool | None = None
    nutrition_present: bool | None = None
    field_provenance: Mapping[str, str] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if self.source != "esselunga":
            raise ValidationError("source must be esselunga")
        sanitize_url(self.source_url)
        if not self.retailer_product_id.strip():
            raise ValidationError("retailer_product_id is required")
        if not self.name.strip():
            raise ValidationError("name is required")
        format_utc(self.observed_at_utc)
        if self.scope_type not in SCOPE_TYPES or self.scope_type == "not_applicable":
            raise ValidationError("accepted candidates require an explicit online scope")
        if self.currency != "EUR":
            raise ValidationError("currency must be EUR")
        parse_decimal_price(self.current_price)
        for optional in (self.unit_price, self.reference_price, self.promotion_price):
            if optional is not None:
                parse_decimal_price(optional)
        required_provenance = {
            "source_url",
            "retailer_product_id",
            "name",
            "current_price",
            "currency",
            "scope_type",
            "observed_at_utc",
        }
        if not required_provenance.issubset(self.field_provenance):
            raise ValidationError("required field provenance is incomplete")

    def to_dict(self) -> dict[str, Any]:
        optional_fields = {
            "brand": self.brand,
            "package_text": self.package_text,
            "unit_price": decimal_text(self.unit_price),
            "reference_price": decimal_text(self.reference_price),
            "promotion_price": decimal_text(self.promotion_price),
            "promotion_start": self.promotion_start,
            "promotion_end": self.promotion_end,
            "promotion_text": self.promotion_text,
            "online_available": self.online_available,
            "image_url": self.image_url,
            "ingredients_present": self.ingredients_present,
            "nutrition_present": self.nutrition_present,
        }
        return {
            "source": self.source,
            "source_url": sanitize_url(self.source_url),
            "retailer_product_id": self.retailer_product_id,
            "observed_at_utc": format_utc(self.observed_at_utc),
            "scope_type": self.scope_type,
            "scope_reference": self.scope_reference,
            "current_price": decimal_text(self.current_price),
            "currency": self.currency,
            "name": self.name,
            **optional_fields,
            "field_presence": {
                key: value is not None for key, value in optional_fields.items()
            },
            "field_provenance": dict(sorted(self.field_provenance.items())),
        }


@dataclass(frozen=True)
class Rejection:
    source_url: str
    source_key: str | None
    reason: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_url": sanitize_url(self.source_url),
            "source_key": self.source_key,
            "reason": self.reason,
        }


@dataclass
class ParseBatch:
    candidates: list[Candidate] = field(default_factory=list)
    rejections: list[Rejection] = field(default_factory=list)
    next_urls: list[str] = field(default_factory=list)


def _first(mapping: Mapping[str, Any], names: Iterable[str]) -> Any:
    for name in names:
        if name in mapping:
            return mapping[name]
    return None


def _presence(value: Any) -> bool | None:
    if value is None:
        return None
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, (list, dict)):
        return bool(value)
    return True


def _product_objects(payload: Any) -> list[Mapping[str, Any]]:
    if isinstance(payload, list):
        return [item for item in payload if isinstance(item, Mapping)]
    if not isinstance(payload, Mapping):
        return []
    for key in ("products", "items", "listings", "results"):
        value = payload.get(key)
        if isinstance(value, list):
            return [item for item in value if isinstance(item, Mapping)]
    if payload.get("@type") == "Product" or any(
        key in payload for key in ("productId", "productID", "sku")
    ):
        return [payload]
    return []


def _candidate_from_mapping(
    item: Mapping[str, Any],
    page_url: str,
    observed_at: datetime,
    scope_type: str,
    scope_reference: str | None,
    pointer: str,
) -> Candidate:
    product_id = _first(item, ("id", "productId", "productID", "sku", "code"))
    name = _first(item, ("name", "productName", "title", "description"))
    item_url = _first(item, ("url", "source_url", "productUrl")) or page_url
    item_url = parse.urljoin(page_url, str(item_url))
    price_block = item.get("price")
    offers = item.get("offers")
    if isinstance(price_block, Mapping):
        current_raw = _first(price_block, ("current", "currentPrice", "value", "amount"))
        currency = _first(price_block, ("currency", "priceCurrency")) or "EUR"
        unit_raw = _first(price_block, ("unit", "unitPrice"))
        reference_raw = _first(price_block, ("reference", "referencePrice", "oldPrice"))
    else:
        current_raw = _first(item, ("current_price", "currentPrice", "salePrice", "price"))
        currency = _first(item, ("currency", "priceCurrency")) or "EUR"
        unit_raw = _first(item, ("unit_price", "unitPrice"))
        reference_raw = _first(item, ("reference_price", "referencePrice", "oldPrice"))
    if isinstance(offers, Mapping):
        current_raw = _first(offers, ("price", "lowPrice")) or current_raw
        currency = _first(offers, ("priceCurrency", "currency")) or currency
        availability_raw = offers.get("availability")
    else:
        availability_raw = None
    promotion = item.get("promotion") if isinstance(item.get("promotion"), Mapping) else {}
    promotion_price_raw = _first(promotion, ("price", "promotionPrice"))
    available = _first(item, ("availableOnline", "onlineAvailable", "availability"))
    if available is None:
        available = availability_raw
    if isinstance(available, str):
        lowered = available.lower()
        if "instock" in lowered or lowered in {"true", "available", "orderable"}:
            available = True
        elif "outofstock" in lowered or lowered in {"false", "unavailable"}:
            available = False
        else:
            available = None
    if available not in (True, False, None):
        available = None
    if product_id is None:
        raise ValidationError("missing stable retailer product identifier")
    if name is None or not str(name).strip():
        raise ValidationError("missing product name")
    if str(currency).upper() not in {"EUR", "€"}:
        raise ValidationError("non-EUR currency")
    current_price = parse_decimal_price(current_raw)
    provenance = {
        "source_url": f"{pointer}.url|page_url",
        "retailer_product_id": f"{pointer}.id|productId|sku|code",
        "name": f"{pointer}.name|productName|title|description",
        "current_price": f"{pointer}.price.current|offers.price|currentPrice",
        "currency": f"{pointer}.price.currency|offers.priceCurrency|default:EUR",
        "scope_type": "run_context.scope_type",
        "observed_at_utc": "run_context.observed_at_utc",
    }
    optional_sources = {
        "brand": "brand",
        "package_text": "package|packageText|size",
        "unit_price": "price.unit|unitPrice",
        "reference_price": "price.reference|referencePrice|oldPrice",
        "promotion_price": "promotion.price|promotionPrice",
        "promotion_start": "promotion.start|validFrom",
        "promotion_end": "promotion.end|validThrough",
        "promotion_text": "promotion.text|description",
        "online_available": "availableOnline|onlineAvailable|availability",
        "image_url": "image|imageUrl",
        "ingredients_present": "ingredients|ingredientsText",
        "nutrition_present": "nutrition|nutritionFacts",
    }
    for field_name, source_name in optional_sources.items():
        provenance[field_name] = f"{pointer}.{source_name}"
    brand_value = _first(item, ("brand", "brandName"))
    if isinstance(brand_value, Mapping):
        brand_value = brand_value.get("name")
    image_value = _first(item, ("image", "imageUrl"))
    if isinstance(image_value, list):
        image_value = image_value[0] if image_value else None
    return Candidate(
        source="esselunga",
        source_url=item_url,
        retailer_product_id=str(product_id).strip(),
        observed_at_utc=observed_at,
        scope_type=scope_type,
        scope_reference=scope_reference,
        current_price=current_price,
        currency="EUR",
        name=str(name).strip(),
        brand=str(brand_value).strip() if brand_value not in (None, "") else None,
        package_text=(
            str(_first(item, ("package", "packageText", "size"))).strip()
            if _first(item, ("package", "packageText", "size")) not in (None, "")
            else None
        ),
        unit_price=optional_price(unit_raw),
        reference_price=optional_price(reference_raw),
        promotion_price=optional_price(promotion_price_raw),
        promotion_start=_first(promotion, ("start", "validFrom")),
        promotion_end=_first(promotion, ("end", "validThrough")),
        promotion_text=_first(promotion, ("text", "description")),
        online_available=available,
        image_url=str(image_value) if image_value not in (None, "") else None,
        ingredients_present=_presence(_first(item, ("ingredients", "ingredientsText"))),
        nutrition_present=_presence(_first(item, ("nutrition", "nutritionFacts"))),
        field_provenance=provenance,
    )


def parse_json_payload(
    payload: Any,
    source_url: str,
    observed_at: datetime,
    scope_type: str,
    scope_reference: str | None,
    limit: int = 20,
) -> ParseBatch:
    batch = ParseBatch()
    seen: set[str] = set()
    objects = _product_objects(payload)
    for index, item in enumerate(objects):
        source_key = _first(item, ("id", "productId", "productID", "sku", "code"))
        try:
            candidate = _candidate_from_mapping(
                item,
                source_url,
                observed_at,
                scope_type,
                scope_reference,
                f"$.products[{index}]",
            )
        except ValidationError as exc:
            batch.rejections.append(Rejection(source_url, str(source_key) if source_key else None, str(exc)))
            continue
        identity = f"{candidate.retailer_product_id}|{sanitize_url(candidate.source_url)}"
        if identity in seen:
            batch.rejections.append(Rejection(source_url, candidate.retailer_product_id, "duplicate candidate"))
            continue
        seen.add(identity)
        batch.candidates.append(candidate)
        if len(batch.candidates) >= limit:
            break
    if isinstance(payload, Mapping):
        next_value = _first(payload, ("next", "nextPage", "next_url"))
        if isinstance(next_value, str) and next_value:
            try:
                batch.next_urls.append(sanitize_url(parse.urljoin(source_url, next_value)))
            except ValidationError:
                pass
    return batch


class StructuredHTMLParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.links: list[str] = []
        self.scripts: list[str] = []
        self.json_blocks: list[str] = []
        self._json_type = False
        self._json_parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "a" and values.get("href"):
            self.links.append(values["href"] or "")
        if tag == "script":
            if values.get("src"):
                self.scripts.append(values["src"] or "")
            script_type = (values.get("type") or "").lower()
            self._json_type = script_type in {"application/ld+json", "application/json"}
            self._json_parts = []

    def handle_data(self, data: str) -> None:
        if self._json_type:
            self._json_parts.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._json_type:
            value = "".join(self._json_parts).strip()
            if value:
                self.json_blocks.append(value)
            self._json_type = False
            self._json_parts = []


def parse_html_payload(
    body: bytes,
    source_url: str,
    observed_at: datetime,
    scope_type: str,
    scope_reference: str | None,
    limit: int = 20,
) -> tuple[ParseBatch, StructuredHTMLParser]:
    parser = StructuredHTMLParser()
    parser.feed(body.decode("utf-8", errors="replace"))
    combined = ParseBatch()
    seen: set[str] = set()
    for block in parser.json_blocks:
        try:
            payload = json.loads(block, parse_float=Decimal)
        except (json.JSONDecodeError, InvalidOperation):
            continue
        nodes: list[Any]
        if isinstance(payload, Mapping) and isinstance(payload.get("@graph"), list):
            nodes = payload["@graph"]
        else:
            nodes = [payload]
        for node in nodes:
            batch = parse_json_payload(
                node,
                source_url,
                observed_at,
                scope_type,
                scope_reference,
                limit=limit - len(combined.candidates),
            )
            for candidate in batch.candidates:
                identity = f"{candidate.retailer_product_id}|{candidate.source_url}"
                if identity not in seen and len(combined.candidates) < limit:
                    seen.add(identity)
                    combined.candidates.append(candidate)
            combined.rejections.extend(batch.rejections)
            combined.next_urls.extend(batch.next_urls)
    return combined, parser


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
            url,
            method="GET",
            headers={"User-Agent": user_agent, "Accept": "text/html,application/json,text/plain,*/*;q=0.5"},
        )
        try:
            with self.opener.open(req, timeout=self.timeout_seconds) as response:
                data = response.read(MAX_RESPONSE_BYTES + 1)
                truncated = len(data) > MAX_RESPONSE_BYTES
                return HttpResponse(
                    int(response.status),
                    data[:MAX_RESPONSE_BYTES],
                    {"Content-Type": response.headers.get("Content-Type", "")},
                    truncated,
                )
        except error.HTTPError as exc:
            data = exc.read(MAX_RESPONSE_BYTES + 1)
            truncated = len(data) > MAX_RESPONSE_BYTES
            return HttpResponse(
                int(exc.code),
                data[:MAX_RESPONSE_BYTES],
                {
                    "Content-Type": exc.headers.get("Content-Type", ""),
                    "Location": exc.headers.get("Location", ""),
                },
                truncated,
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
    status: int | None
    content_type: str | None
    byte_count: int
    redirect_class: str
    cache_status: str
    payload_sha256: str
    parser_version: str
    stop_reason: str | None
    body_truncated: bool
    context_indicators: list[str]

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
        if pattern == "":
            return False
        end_anchored = pattern.endswith("$")
        if end_anchored:
            pattern = pattern[:-1]
        expression = re.escape(pattern).replace(r"\*", ".*")
        expression = "^" + expression + ("$" if end_anchored else "")
        return re.search(expression, path) is not None

    def allows(self, url: str) -> bool:
        sanitized = sanitize_url(url)
        target = parse.urlsplit(sanitized)
        path = target.path or "/"
        product_token = USER_AGENT.split("/", 1)[0].lower()
        specific: list[tuple[int, tuple[list[str], list[tuple[str, str]]]]] = []
        for group in self.groups:
            matching_agents = [
                agent
                for agent in group[0]
                if agent != "*"
                and agent
                and (
                    agent == product_token
                    or (
                        product_token.startswith(agent)
                        and len(agent) >= len(ROBOTS_AGENT_MIN_PREFIX)
                    )
                )
            ]
            if matching_agents:
                specific.append((max(len(agent) for agent in matching_agents), group))
        if specific:
            longest_agent = max(length for length, _ in specific)
            selected = [group for length, group in specific if length == longest_agent]
        else:
            selected = [
                group for group in self.groups if any(agent == "*" for agent in group[0])
            ]
        matching: list[tuple[int, bool]] = []
        for _, rules in selected:
            for directive, pattern in rules:
                if self._rule_matches(pattern, path):
                    specificity = len(pattern.replace("*", "").rstrip("$"))
                    matching.append((specificity, directive == "allow"))
        if not matching:
            return True
        longest = max(item[0] for item in matching)
        return any(allowed for specificity, allowed in matching if specificity == longest)

    def sitemaps(self) -> list[str]:
        result: list[str] = []
        for line in self.text.splitlines():
            if line.lower().startswith("sitemap:"):
                raw = line.split(":", 1)[1].strip()
                try:
                    result.append(sanitize_url(raw))
                except ValidationError:
                    continue
        return result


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
        self.context_indicators: set[str] = set()
        self.robots: dict[str, RobotsRules] = {}
        self.stop_reason: str | None = None
        self.last_request_time: float | None = None

    @property
    def request_count(self) -> int:
        return len(self.records)

    def _stop(self, reason: str) -> None:
        if self.stop_reason is None:
            self.stop_reason = reason

    def _wait(self) -> None:
        if self.last_request_time is not None:
            elapsed = self.monotonic() - self.last_request_time
            delay = max(0.0, MIN_INTERVAL_SECONDS - elapsed)
            if delay:
                self.sleeper(delay)

    def _policy_check(self, url: str) -> None:
        sanitized = sanitize_url(url)
        host = parse.urlsplit(sanitized).hostname or ""
        rules = self.robots.get(host)
        if rules is None:
            self._stop("robots_not_loaded")
            raise StopRun(self.stop_reason)
        allowed = rules.allows(sanitized)
        self.policy_decisions.append(
            {
                "observed_at_utc": format_utc(self.clock()),
                "sanitized_url": sanitized,
                "path_class": classify_path(sanitized),
                "allowed": allowed,
                "reason": "robots_allow" if allowed else "robots_disallow",
            }
        )
        if not allowed:
            self._stop("robots_disallow")
            raise StopRun(self.stop_reason)

    def fetch(self, url: str, path_class: str | None = None, robots_request: bool = False) -> HttpResponse:
        if self.stop_reason:
            raise StopRun(self.stop_reason)
        sanitized = sanitize_url(url)
        host = parse.urlsplit(sanitized).hostname or ""
        if not robots_request:
            self._policy_check(sanitized)
        if self.request_count >= self.max_requests:
            self._stop("request_budget_exhausted")
            raise StopRun(self.stop_reason)
        self._wait()
        observed = self.clock()
        number = self.request_count + 1
        self.last_request_time = self.monotonic()
        actual_class = path_class or classify_path(sanitized)
        try:
            response = self.transport.get(sanitized, USER_AGENT)
        except TransportError:
            observed_indicators = context_indicators(b"", sanitized, "")
            self.context_indicators.update(observed_indicators)
            record = RequestRecord(
                number,
                format_utc(observed),
                "GET",
                sanitized,
                actual_class,
                None,
                None,
                0,
                "none",
                "live",
                EMPTY_SHA256,
                PARSER_VERSION,
                "transport_error",
                False,
                observed_indicators,
            )
            self.records.append(record)
            self.writer.write_body(number, actual_class, b"")
            self._stop("transport_error")
            raise StopRun(self.stop_reason)

        content_type = response.headers.get("Content-Type", "").split(";", 1)[0].strip().lower()
        stop_reason: str | None = None
        redirect_class = "none"
        location = response.headers.get("Location", "")
        if response.status in STOP_STATUSES:
            stop_reason = f"http_{response.status}"
        elif 300 <= response.status < 400:
            if not location:
                redirect_class = "missing_location"
                stop_reason = "abnormal_redirect"
            else:
                target = parse.urljoin(sanitized, location)
                try:
                    target = sanitize_url(target)
                except ValidationError:
                    redirect_class = "outside_allowed_hosts"
                    stop_reason = "redirect_outside_allowed_hosts"
                else:
                    if protected_path(target):
                        redirect_class = "protected"
                        stop_reason = "protected_redirect"
                    else:
                        redirect_class = "same_host_safe" if parse.urlsplit(target).hostname == host else "allowed_host_safe"
        elif response.status >= 400:
            stop_reason = f"abnormal_http_{response.status}"
        elif response.truncated:
            stop_reason = "response_too_large"
        elif not robots_request:
            stop_reason = challenge_marker(response.body, content_type)

        observed_indicators = context_indicators(response.body, sanitized, content_type)
        self.context_indicators.update(observed_indicators)
        record = RequestRecord(
            number,
            format_utc(observed),
            "GET",
            sanitized,
            actual_class,
            response.status,
            content_type or None,
            len(response.body),
            redirect_class,
            "live",
            hashlib.sha256(response.body).hexdigest(),
            PARSER_VERSION,
            stop_reason,
            response.truncated,
            observed_indicators,
        )
        self.records.append(record)
        self.writer.write_body(number, actual_class, response.body)
        if stop_reason:
            self._stop(stop_reason)
            raise StopRun(self.stop_reason)

        if 300 <= response.status < 400:
            target = sanitize_url(parse.urljoin(sanitized, location))
            if robots_request:
                if parse.urlsplit(target).hostname != host or not parse.urlsplit(target).path.endswith("robots.txt"):
                    self._stop("robots_redirect_not_safe")
                    self.records[-1].stop_reason = self.stop_reason
                    raise StopRun(self.stop_reason)
            else:
                self._policy_check(target)
            return self.fetch(target, path_class=actual_class, robots_request=robots_request)
        return response

    def manifest(
        self,
        started: datetime,
        ended: datetime,
        termination_condition: str,
        discovery_caps: Mapping[str, int],
        discovery_counts: Mapping[str, int],
    ) -> dict[str, Any]:
        return {
            "manifest_version": MANIFEST_VERSION,
            "parser_version": PARSER_VERSION,
            "mode": "live",
            "user_agent": USER_AGENT,
            "started_at_utc": format_utc(started),
            "ended_at_utc": format_utc(ended),
            "max_requests": self.max_requests,
            "request_count": self.request_count,
            "requests_used": self.request_count,
            "requests_authorized": self.max_requests,
            "termination_condition": termination_condition,
            "discovery_caps": dict(discovery_caps),
            "discovery_counts": dict(discovery_counts),
            "concurrency": 1,
            "minimum_interval_seconds": MIN_INTERVAL_SECONDS,
            "stopped": self.stop_reason is not None,
            "stop_reason": self.stop_reason,
            "context_indicators": sorted(self.context_indicators),
            "policy_decisions": self.policy_decisions,
            "requests": [record.to_dict() for record in self.records],
        }


def discover_targets(body: bytes, base_url: str, content_type: str) -> list[tuple[str, str]]:
    discovered: list[tuple[int, int, int, str, str]] = []
    seen: set[str] = set()

    def add(raw: str, priority: int, kind: str) -> None:
        try:
            url = sanitize_url(parse.urljoin(base_url, html.unescape(raw)))
        except ValidationError:
            return
        if protected_path(url) or url in seen:
            return
        path = parse.urlsplit(url).path.lower()
        if kind == "static_asset" and not path.endswith(".js"):
            return
        if kind == "page" and not any(
            token in path for token in ("product", "prodot", "catalog", "categor", "customer-faq")
        ):
            return
        seen.add(url)
        vendor_rank = 0
        library_path_rank = 0
        if kind == "static_asset":
            filename = Path(path).name
            normalized_name = filename.split(".", 1)[0].split("-", 1)[0]
            vendor_rank = int(normalized_name in VENDOR_LIBRARY_NAMES)
            library_path_rank = int(any(part in {"lib", "libs", "vendor", "vendors"} for part in path.split("/")))
        discovered.append((priority, vendor_rank, library_path_rank, url, classify_path(url)))

    lowered_type = content_type.lower()
    text = body.decode("utf-8", errors="replace")
    if "html" in lowered_type:
        parser = StructuredHTMLParser()
        parser.feed(text)
        for link in parser.links:
            add(link, 1, "page")
        for script_src in parser.scripts:
            add(script_src, 3, "static_asset")
    elif "javascript" in lowered_type or base_url.lower().endswith(".js"):
        for match in re.findall(r"[\"'](https://spesaonline\.esselunga\.it/[^\"']+|/commerce/nav/[^\"']+)[\"']", text):
            add(match, 2, "page")
    elif "xml" in lowered_type or base_url.lower().endswith(".xml"):
        for match in re.findall(r"<loc>\s*([^<]+)\s*</loc>", text, flags=re.IGNORECASE):
            add(match, 1, "page")
    discovered.sort(key=lambda value: (value[0], value[1], value[2], value[3]))
    return [(url, kind) for _, _, _, url, kind in discovered]


def context_indicators(body: bytes, url: str, content_type: str) -> list[str]:
    text = ""
    if any(kind in content_type.lower() for kind in ("html", "json", "text")):
        text = body.decode("utf-8", errors="ignore").lower()
    indicators: list[str] = []
    patterns = {
        "address_or_postcode_required": ("inserisci il tuo indirizzo", "inserisci il cap", "indirizzo di consegna"),
        "service_or_store_selection": ("scegli il servizio", "seleziona il negozio", "scegli il negozio"),
        "onboarding_route": ("/onboarding",),
        "price_after_context": ("visualizzare i prezzi", "vedere i prezzi", "prezzi e assortimento"),
    }
    combined = text + " " + parse.urlsplit(url).path.lower()
    for label, needles in patterns.items():
        if any(needle in combined for needle in needles):
            indicators.append(label)
    return indicators


def merge_batch(
    target: ParseBatch,
    incoming: ParseBatch,
    identities: set[str],
    limit: int = CANDIDATE_LIMIT,
) -> None:
    for candidate in incoming.candidates:
        identity = f"{candidate.retailer_product_id}|{candidate.source_url}"
        if identity in identities:
            target.rejections.append(Rejection(candidate.source_url, candidate.retailer_product_id, "duplicate candidate across responses"))
        elif len(target.candidates) < limit:
            identities.add(identity)
            target.candidates.append(candidate)
    target.rejections.extend(incoming.rejections)
    target.next_urls.extend(incoming.next_urls)


def classify_source_result(
    valid_candidate_count: int,
    discovery_pagination_demonstrated: bool,
    context_blocked: bool,
) -> str:
    if valid_candidate_count >= 10 and discovery_pagination_demonstrated and not context_blocked:
        return "CONNECTOR_CANDIDATE"
    if valid_candidate_count >= 1:
        return "PARTIAL_PUBLIC_ONLY"
    if context_blocked:
        return "BLOCKED_BY_CONTEXT"
    return "NOT_FEASIBLE"


def parse_response(
    response: HttpResponse,
    source_url: str,
    observed_at: datetime,
) -> tuple[ParseBatch, list[tuple[str, str]]]:
    content_type = response.headers.get("Content-Type", "").split(";", 1)[0].lower()
    if "json" in content_type:
        try:
            payload = json.loads(response.body.decode("utf-8"), parse_float=Decimal)
        except (UnicodeDecodeError, json.JSONDecodeError, InvalidOperation):
            return ParseBatch(rejections=[Rejection(source_url, None, "malformed JSON payload")]), []
        batch = parse_json_payload(payload, source_url, observed_at, "unknown_online", None)
        return batch, discover_targets(response.body, source_url, content_type)
    if "html" in content_type:
        batch, _ = parse_html_payload(response.body, source_url, observed_at, "unknown_online", None)
        return batch, discover_targets(response.body, source_url, content_type)
    return ParseBatch(), discover_targets(response.body, source_url, content_type)


def repository_local_root() -> Path:
    return Path(__file__).resolve().parents[2] / ".local"


def validate_live_output_root(output_root: Path) -> Path:
    local_root = repository_local_root().resolve()
    resolved = output_root.resolve()
    try:
        relative = resolved.relative_to(local_root)
    except ValueError as exc:
        raise ValidationError("live output root must be inside the repository .local directory") from exc
    if not relative.parts:
        raise ValidationError("live output root must be a dedicated child of .local")
    if resolved.exists() and any(resolved.iterdir()):
        raise ValidationError("live output root already contains evidence; refusing to overwrite it")
    return resolved


def run_live(output_root: Path, max_requests: int, transport: Transport | None = None) -> dict[str, Any]:
    ensure_live_gate()
    if transport is None:
        output_root = validate_live_output_root(output_root)
    writer = EvidenceWriter(output_root)
    session = ProbeSession(transport or UrllibTransport(), writer, max_requests)
    started = utc_now()
    combined = ParseBatch()
    identities: set[str] = set()
    indicators: set[str] = set()
    discovery_targets: list[dict[str, str]] = []
    queue: list[tuple[str, str]] = []
    visited: set[str] = set()
    pagination_responses = 0
    skipped_static_targets = 0
    skipped_page_targets = 0
    termination_condition = "discovery_queue_exhausted"

    try:
        robots_response = session.fetch(ROBOTS_URL, "robots", robots_request=True)
        robots_type = robots_response.headers.get("Content-Type", "").lower()
        if robots_response.status != 200 or not any(kind in robots_type for kind in ("text", "plain")):
            session._stop("robots_unavailable_or_abnormal")
            raise StopRun(session.stop_reason)
        session.robots[ONLINE_HOST] = RobotsRules(ROBOTS_URL, robots_response.body)
        landing_response = session.fetch(LANDING_URL, "landing")
        landing_url = session.records[-1].sanitized_url
        batch, targets = parse_response(landing_response, landing_url, utc_now())
        merge_batch(combined, batch, identities)
        indicators.update(context_indicators(landing_response.body, landing_url, session.records[-1].content_type or ""))
        queue.extend(targets)
        for sitemap in session.robots[ONLINE_HOST].sitemaps():
            if parse.urlsplit(sitemap).hostname == ONLINE_HOST:
                queue.append((sitemap, "sitemap"))
        if FAQ_URL not in {url for url, _ in queue}:
            queue.append((FAQ_URL, "public_page"))

        static_count = 0
        page_count = 0
        while (
            queue
            and session.request_count < max_requests
            and len(combined.candidates) < CANDIDATE_LIMIT
        ):
            target, kind = queue.pop(0)
            target = sanitize_url(target)
            if target in visited or target in {ROBOTS_URL, LANDING_URL}:
                continue
            if kind == "static_asset" and static_count >= STATIC_ASSET_REQUEST_CAP:
                skipped_static_targets += 1
                continue
            if kind != "static_asset" and page_count >= PAGE_REQUEST_CAP:
                skipped_page_targets += 1
                continue
            visited.add(target)
            discovery_targets.append({"sanitized_url": target, "path_class": kind})
            response = session.fetch(target, kind)
            if kind == "static_asset":
                static_count += 1
            else:
                page_count += 1
            actual_url = session.records[-1].sanitized_url
            batch, targets = parse_response(response, actual_url, utc_now())
            if batch.next_urls:
                pagination_responses += 1
            merge_batch(combined, batch, identities)
            indicators.update(context_indicators(response.body, actual_url, session.records[-1].content_type or ""))
            known = {url for url, _ in queue} | visited
            for item in targets:
                if item[0] not in known:
                    queue.append(item)
    except StopRun:
        pass

    if session.stop_reason:
        termination_condition = session.stop_reason
    elif session.request_count >= max_requests:
        session._stop("request_budget_exhausted")
        termination_condition = session.stop_reason
    elif len(combined.candidates) >= CANDIDATE_LIMIT:
        termination_condition = "candidate_limit_reached"
    elif queue:
        termination_condition = "discovery_caps_reached"

    ended = utc_now()
    indicators.update(session.context_indicators)
    context_stop = session.stop_reason in {
        "robots_disallow",
        "protected_redirect",
        "captcha_validation",
        "human_verification",
        "cloudflare_challenge",
        "access_denied_content",
    }
    context_blocked = context_stop or (
        not combined.candidates
        and "price_after_context" in indicators
        and bool(indicators & {"address_or_postcode_required", "service_or_store_selection", "onboarding_route"})
    )
    source_result = classify_source_result(
        len(combined.candidates),
        pagination_responses > 0 and len(combined.candidates) >= 10,
        context_blocked,
    )
    if source_result not in SOURCE_RESULTS:
        raise AssertionError("invalid source result")
    discovery_caps = {
        "static_asset_requests": STATIC_ASSET_REQUEST_CAP,
        "page_requests": PAGE_REQUEST_CAP,
        "accepted_candidates": CANDIDATE_LIMIT,
    }
    discovery_counts = {
        "static_asset_requests": static_count,
        "page_requests": page_count,
        "accepted_candidates": len(combined.candidates),
        "skipped_static_targets": skipped_static_targets,
        "skipped_page_targets": skipped_page_targets,
        "remaining_queue_targets": len(queue),
    }
    manifest = session.manifest(
        started,
        ended,
        termination_condition,
        discovery_caps,
        discovery_counts,
    )
    result = {
        "run_version": 1,
        "parser_version": PARSER_VERSION,
        "source_result": source_result,
        "scope_type": combined.candidates[0].scope_type if combined.candidates else "not_applicable",
        "valid_candidate_count": len(combined.candidates),
        "rejection_count": len(combined.rejections),
        "context_indicators": sorted(indicators),
        "requests_used": session.request_count,
        "requests_authorized": max_requests,
        "termination_condition": termination_condition,
        "discovery_caps": discovery_caps,
        "discovery_counts": discovery_counts,
        "discovery_targets": discovery_targets,
        "pagination_demonstrated": pagination_responses > 0,
        "stop_reason": session.stop_reason,
        "candidates": [candidate.to_dict() for candidate in combined.candidates],
        "rejections": [rejection.to_dict() for rejection in combined.rejections],
    }
    writer.write_json("manifest.json", manifest)
    writer.write_json("result.json", result)
    return {**result, "request_count": session.request_count, "output_root": str(output_root)}


def fixture_path() -> Path:
    return Path(__file__).with_name("fixtures") / "synthetic_catalog.json"


def replay_fixture(path: Path | None = None) -> dict[str, Any]:
    fixture = path or fixture_path()
    payload = json.loads(fixture.read_text(encoding="utf-8"), parse_float=Decimal)
    if payload.get("fixture_kind") != "synthetic_minimized_replay":
        raise ValidationError("offline replay accepts only the declared synthetic minimized fixture")
    observed = parse_utc(payload["observed_at_utc"])
    scope_type = payload["scope_type"]
    scope_reference = payload.get("scope_reference")
    combined = ParseBatch()
    identities: set[str] = set()
    pages = payload.get("pages")
    if not isinstance(pages, list):
        raise ValidationError("fixture pages must be a list")
    page_urls = {page.get("source_url") for page in pages if isinstance(page, Mapping)}
    pagination_links = 0
    for page in pages:
        if not isinstance(page, Mapping):
            combined.rejections.append(Rejection(LANDING_URL, None, "schema drift: page is not an object"))
            continue
        source_url = sanitize_url(str(page.get("source_url")))
        batch = parse_json_payload(page, source_url, observed, scope_type, scope_reference)
        for next_url in batch.next_urls:
            if next_url in page_urls:
                pagination_links += 1
        merge_batch(combined, batch, identities)
    result = {
        "mode": "offline_synthetic_replay",
        "fixture": fixture.as_posix(),
        "fixture_sha256": hashlib.sha256(fixture.read_bytes()).hexdigest(),
        "parser_version": PARSER_VERSION,
        "network_requests": 0,
        "page_count": len(pages),
        "pagination_links_followed": pagination_links,
        "accepted_count": len(combined.candidates),
        "rejected_count": len(combined.rejections),
        "accepted_ids": [candidate.retailer_product_id for candidate in combined.candidates],
        "rejections": [rejection.to_dict() for rejection in combined.rejections],
        "classification": "synthetic_replay_only_not_source_evidence",
    }
    return result


def ensure_live_gate(environ: Mapping[str, str] | None = None) -> None:
    environment = os.environ if environ is None else environ
    if environment.get(LIVE_GATE) != LIVE_GATE_VALUE:
        raise ProbeError(
            f"live mode refused: set {LIVE_GATE}={LIVE_GATE_VALUE} only for the single authorized invocation"
        )


def positive_max_requests(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if not 1 <= parsed <= MAX_REQUESTS:
        raise argparse.ArgumentTypeError(f"must be between 1 and {MAX_REQUESTS}")
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Bounded Esselunga public-web feasibility probe (not a production connector)."
    )
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--offline", action="store_true", help="parse the tracked synthetic minimized replay; no network")
    mode.add_argument("--live", action="store_true", help=f"run the gated live probe; requires {LIVE_GATE}=1")
    parser.add_argument(
        "--max-requests",
        type=positive_max_requests,
        default=MAX_REQUESTS,
        help=f"hard request ceiling for live mode (1-{MAX_REQUESTS}; default {MAX_REQUESTS})",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        help="gitignored live evidence directory (required for --live; unused offline)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.offline:
        if args.output_root is not None:
            parser.error("--output-root is only valid with --live")
        print(json.dumps(replay_fixture(), indent=2, sort_keys=True))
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
