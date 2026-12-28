"""Bounded Step 0.7 authenticated Esselunga web-catalogue experiment.

This is a one-shot research harness, not a connector or catalogue crawler.  The
operator authenticates in a dedicated external browser profile.  The program
never reads credential fields or exports browser-managed session state, and it
retains only minimized JSON metadata.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import stat
import sys
import time
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from decimal import Decimal, InvalidOperation
from pathlib import Path
from typing import Any, Callable, Iterable, Mapping, Protocol, Sequence
from urllib.parse import parse_qsl, urljoin, urlsplit


STEP_ID = "00-07-01"
PARSER_VERSION = "esselunga-authenticated-catalogue-discovery/0.1.0"
LIVE_GATE_NAME = "FOOD_MANAGER_RUN_LIVE_ESSELUNGA_AUTH"
LIVE_GATE_VALUE = "1"
USER_AGENT_PRODUCT = "FoodManagerPersonalResearch"
USER_AGENT_SUFFIX = "FoodManagerPersonalResearch/0.2"
ROBOTS_URL = "https://spesaonline.esselunga.it/robots.txt"
CATALOGUE_URL = "https://spesaonline.esselunga.it/commerce/nav/supermercato"
ONLINE_HOST = "spesaonline.esselunga.it"
PHASE_REQUEST_CAPS = {"prepare": 200, "discover": 250}
COMBINED_REQUEST_CAP = 450
DISCOVERY_ACTION_CAP = 5
DISCOVERY_PAGE_CAP = 3
DISCOVERY_CANDIDATE_CAP = 20
ACTION_INTERVAL_SECONDS = 5.0
PHASE_TIME_CAPS = {"prepare": 900.0, "discover": 240.0}
MAX_ROBOTS_BYTES = 128 * 1024
MAX_CATALOGUE_BODY_BYTES = 2 * 1024 * 1024
ABNORMAL_MIN_REQUESTS = 20
ABNORMAL_ERROR_COUNT = 5
ABNORMAL_ERROR_RATIO = Decimal("0.25")
SOURCE_RESULTS = frozenset(
    {
        "AUTHENTICATED_BATCH_CANDIDATE",
        "AUTHENTICATED_PARTIAL",
        "REAUTH_REQUIRED",
        "BLOCKED_BY_PROTECTION",
        "NOT_FEASIBLE",
    }
)
PROTECTION_STOPS = frozenset(
    {
        "robots_disallow",
        "robots_unavailable_or_abnormal",
        "http_401",
        "http_403",
        "http_429",
        "challenge_or_access_denial",
        "protected_or_abnormal_redirect",
        "unexpected_top_level_host",
        "abnormal_response_rate",
    }
)
SENSITIVE_QUERY_NAMES = frozenset(
    {
        "address",
        "auth",
        "code",
        "customer",
        "email",
        "jwt",
        "password",
        "postcode",
        "redirect_uri",
        "state",
        "token",
    }
)
FORBIDDEN_MUTATION_TOKENS = frozenset(
    {
        "account",
        "address",
        "cart",
        "checkout",
        "customer-profile",
        "fidelity",
        "fidaty",
        "loyalty",
        "order",
        "payment",
        "profile",
        "purchase",
        "terms",
    }
)
AUTH_TOKENS = frozenset(
    {"auth", "authentication", "login", "otp", "signin", "sso", "two-factor"}
)
SERVICE_CONTEXT_TOKENS = frozenset(
    {"service", "store", "supermarket", "supermercato", "visit"}
)
CATALOGUE_TOKENS = frozenset(
    {
        "assortment",
        "catalog",
        "category",
        "listing",
        "navigation",
        "product",
        "products",
        "search",
        "supermarket",
        "supermercato",
    }
)
CHALLENGE_MARKERS = (
    "captcha",
    "access denied",
    "accesso negato",
    "bot detection",
    "cloudflare ray",
    "human verification",
    "verifica di essere umano",
    "verify you are human",
)
TERMS_MARKERS = (
    "accetta le nuove condizioni",
    "accept the new terms",
    "condizioni aggiornate",
    "updated terms",
)


class ExperimentError(RuntimeError):
    """A sanitized, expected experiment failure."""


class ValidationError(ExperimentError):
    """A configuration, path, or contract violation."""


class StopRun(ExperimentError):
    """A mandatory terminal stop; its message is a fixed non-sensitive code."""


class DependencyUnavailable(ExperimentError):
    """The exact isolated runtime dependency is unavailable."""


def utc_now() -> datetime:
    return datetime.now(UTC)


def format_utc(value: datetime) -> str:
    if value.tzinfo is None or value.utcoffset() is None:
        raise ValidationError("observation_time_not_utc")
    return value.astimezone(UTC).isoformat(timespec="microseconds").replace("+00:00", "Z")


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest().upper()


def atomic_json(path: Path, value: Mapping[str, Any]) -> None:
    encoded = json.dumps(value, ensure_ascii=True, indent=2, sort_keys=True) + "\n"
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(encoded, encoding="utf-8", newline="\n")
    os.replace(temporary, path)


def is_esselunga_host(host: str | None) -> bool:
    normalized = (host or "").lower().rstrip(".")
    return normalized == "esselunga.it" or normalized.endswith(".esselunga.it")


def normalized_url_parts(url: str) -> tuple[str, str, str, tuple[str, ...]]:
    try:
        parts = urlsplit(url)
    except ValueError as exc:
        raise ValidationError("malformed_url") from exc
    scheme = parts.scheme.lower()
    host = (parts.hostname or "").lower().rstrip(".")
    path = parts.path or "/"
    if scheme not in {"http", "https"} or not host:
        raise ValidationError("non_http_url")
    names: list[str] = []
    try:
        raw_names = [name for name, _ in parse_qsl(parts.query, keep_blank_values=True)]
    except ValueError as exc:
        raise ValidationError("malformed_query") from exc
    for name in raw_names:
        lowered = name.lower()
        if not re.fullmatch(r"[a-z0-9_.-]{1,64}", lowered):
            lowered = "other"
        if lowered not in names:
            names.append(lowered)
    return scheme, host, path, tuple(sorted(names))


def classify_path(url: str) -> str:
    _, _, path, query_names = normalized_url_parts(url)
    lowered = path.lower()
    tokens = set(filter(None, re.split(r"[^a-z0-9]+", lowered)))
    if lowered.rstrip("/") == "/robots.txt":
        return "robots"
    if any(name in SENSITIVE_QUERY_NAMES for name in query_names):
        return "sensitive_query"
    if tokens & FORBIDDEN_MUTATION_TOKENS:
        return "protected"
    if tokens & AUTH_TOKENS:
        return "authentication"
    if "visit" in tokens or ({"service", "store"} & tokens and "select" in tokens):
        return "service_context"
    if tokens & CATALOGUE_TOKENS:
        if tokens & {"category", "listing", "search"}:
            return "catalogue_listing"
        if tokens & {"product", "products"}:
            return "catalogue_product"
        return "catalogue"
    if any(suffix in lowered for suffix in (".js", ".css", ".map")):
        return "static_asset"
    if lowered in {"", "/", "/commerce/", "/commerce/nav/onboarding"}:
        return "landing"
    return "first_party_other"


def sanitized_request_descriptor(url: str, method: str, resource_type: str) -> dict[str, Any]:
    scheme, host, _, query_names = normalized_url_parts(url)
    return {
        "scheme": scheme,
        "host_class": "esselunga_first_party" if is_esselunga_host(host) else "third_party",
        "path_class": classify_path(url),
        "query_names": list(query_names),
        "method": method.upper(),
        "resource_class": resource_type if resource_type in {
            "document", "stylesheet", "image", "media", "font", "script", "xhr", "fetch", "other"
        } else "other",
    }


def protected_path(url: str) -> bool:
    return classify_path(url) in {"protected", "sensitive_query"}


def browser_user_agent(browser_version: str) -> str:
    match = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)\.(\d+)", browser_version.strip())
    if not match:
        raise ValidationError("browser_version_invalid")
    major = match.group(1)
    return (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        f"Chrome/{major}.0.0.0 Safari/537.36 Edg/{major}.0.0.0 {USER_AGENT_SUFFIX}"
    )


def sanitized_user_agent(browser_version: str) -> str:
    major = browser_version.split(".", 1)[0]
    return f"installed Edge/{major}; suffix {USER_AGENT_SUFFIX}"


def _is_reparse(path: Path) -> bool:
    if not os.path.lexists(path):
        return False
    info = os.lstat(path)
    if stat.S_ISLNK(info.st_mode):
        return True
    attributes = getattr(info, "st_file_attributes", 0)
    reparse_flag = getattr(stat, "FILE_ATTRIBUTE_REPARSE_POINT", 0x400)
    return bool(attributes & reparse_flag)


def _path_key(path: Path) -> str:
    return os.path.normcase(os.path.abspath(os.fspath(path)))


def _is_within(child: Path, parent: Path) -> bool:
    try:
        return os.path.commonpath([_path_key(child), _path_key(parent)]) == _path_key(parent)
    except ValueError:
        return False


def _guard_components(path: Path, stop_at: Path) -> None:
    current = path
    stop_key = _path_key(stop_at)
    while _is_within(current, stop_at):
        if _is_reparse(current):
            raise ValidationError("path_reparse_point")
        if _path_key(current) == stop_key:
            break
        current = current.parent


@dataclass(frozen=True)
class RuntimePaths:
    repository: Path
    evidence: Path
    tooling: Path
    profile: Path
    local_app_data: Path

    @classmethod
    def default(cls, output_root: Path | str) -> "RuntimePaths":
        repository = Path(__file__).resolve().parents[2]
        local_app_data_text = os.environ.get("LOCALAPPDATA")
        if not local_app_data_text:
            raise ValidationError("local_app_data_unavailable")
        local_app_data = Path(local_app_data_text)
        return cls(
            repository=repository,
            evidence=Path(output_root),
            tooling=repository / ".local" / "esselunga-step-00-07-01-tooling",
            profile=local_app_data / "FoodManager" / "esselunga-step-00-07-01-browser-profile",
            local_app_data=local_app_data,
        )


def validate_runtime_paths(paths: RuntimePaths) -> RuntimePaths:
    repository = Path(os.path.abspath(paths.repository))
    evidence = Path(os.path.abspath(paths.evidence))
    tooling = Path(os.path.abspath(paths.tooling))
    profile = Path(os.path.abspath(paths.profile))
    local_app_data = Path(os.path.abspath(paths.local_app_data))
    local_root = repository / ".local"
    expected_evidence = local_root / "esselunga-step-00-07-01"
    expected_tooling = local_root / "esselunga-step-00-07-01-tooling"
    expected_profile = local_app_data / "FoodManager" / "esselunga-step-00-07-01-browser-profile"
    if _path_key(evidence) != _path_key(expected_evidence):
        raise ValidationError("evidence_path_not_exact")
    if _path_key(tooling) != _path_key(expected_tooling):
        raise ValidationError("tooling_path_not_exact")
    if _path_key(profile) != _path_key(expected_profile):
        raise ValidationError("profile_path_not_exact")
    if not _is_within(evidence, local_root) or not _is_within(tooling, local_root):
        raise ValidationError("local_path_escape")
    if _is_within(profile, repository):
        raise ValidationError("profile_inside_repository")
    _guard_components(evidence, repository)
    _guard_components(tooling, repository)
    _guard_components(profile, local_app_data)
    return RuntimePaths(repository, evidence, tooling, profile, local_app_data)


def validate_phase_ownership(paths: RuntimePaths, phase: str) -> None:
    prepare_marker = paths.evidence / "prepare-invocation.json"
    prepare_manifest = paths.evidence / "prepare-manifest.json"
    discover_marker = paths.evidence / "discover-invocation.json"
    if phase == "prepare":
        if prepare_marker.exists():
            raise ValidationError("prepare_already_invoked")
        if paths.profile.exists() or _is_reparse(paths.profile):
            raise ValidationError("profile_preexists_without_ownership")
        if paths.evidence.exists():
            entries = list(paths.evidence.iterdir())
            if entries:
                raise ValidationError("evidence_preexists_without_ownership")
    elif phase == "discover":
        if discover_marker.exists():
            raise ValidationError("discover_already_invoked")
        if not prepare_marker.is_file() or not prepare_manifest.is_file():
            raise ValidationError("prepare_evidence_missing")
        prepared = read_json_object(prepare_manifest)
        if prepared.get("phase_result") != "PREPARED":
            raise ValidationError("preparation_not_successful")
        if not paths.profile.is_dir() or _is_reparse(paths.profile):
            raise ValidationError("dedicated_profile_missing")
    else:
        raise ValidationError("invalid_phase")


def read_json_object(path: Path) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValidationError("invalid_evidence_json") from exc
    if not isinstance(value, dict):
        raise ValidationError("invalid_evidence_json")
    return value


@dataclass(frozen=True)
class RobotsRule:
    allow: bool
    pattern: str


@dataclass(frozen=True)
class RobotsGroup:
    agents: tuple[str, ...]
    rules: tuple[RobotsRule, ...]


class RobotsRules:
    """Conservative RFC-style product-prefix selection and longest-rule match."""

    def __init__(self, body: bytes, product_token: str = USER_AGENT_PRODUCT) -> None:
        if len(body) > MAX_ROBOTS_BYTES:
            raise ValidationError("robots_oversized")
        try:
            text = body.decode("utf-8-sig")
        except UnicodeDecodeError as exc:
            raise ValidationError("robots_not_utf8") from exc
        self.product_token = product_token.lower()
        self.groups = self._parse(text)

    @staticmethod
    def _parse(text: str) -> tuple[RobotsGroup, ...]:
        groups: list[RobotsGroup] = []
        agents: list[str] = []
        rules: list[RobotsRule] = []
        saw_rule = False
        for raw_line in text.splitlines():
            line = raw_line.split("#", 1)[0].strip()
            if not line or ":" not in line:
                continue
            name, value = (part.strip() for part in line.split(":", 1))
            key = name.lower()
            if key == "user-agent":
                if saw_rule and agents:
                    groups.append(RobotsGroup(tuple(agents), tuple(rules)))
                    agents, rules, saw_rule = [], [], False
                if value:
                    agents.append(value.lower())
            elif key in {"allow", "disallow"} and agents:
                saw_rule = True
                if value or key == "allow":
                    rules.append(RobotsRule(key == "allow", value))
        if agents:
            groups.append(RobotsGroup(tuple(agents), tuple(rules)))
        return tuple(groups)

    def selected_groups(self) -> tuple[RobotsGroup, ...]:
        matches: list[tuple[int, RobotsGroup]] = []
        wildcards: list[RobotsGroup] = []
        for group in self.groups:
            specificity = 0
            for agent in group.agents:
                if agent == "*":
                    wildcards.append(group)
                elif self.product_token.startswith(agent):
                    specificity = max(specificity, len(agent))
            if specificity:
                matches.append((specificity, group))
        if matches:
            longest = max(length for length, _ in matches)
            return tuple(group for length, group in matches if length == longest)
        unique: list[RobotsGroup] = []
        for group in wildcards:
            if group not in unique:
                unique.append(group)
        return tuple(unique)

    @staticmethod
    def _match_length(pattern: str, target: str) -> int | None:
        if pattern == "":
            return None
        anchored = pattern.endswith("$")
        raw = pattern[:-1] if anchored else pattern
        expression = "".join(".*" if piece == "*" else re.escape(piece) for piece in raw)
        expression = "^" + expression + ("$" if anchored else "")
        if re.search(expression, target):
            return len(raw.replace("*", ""))
        return None

    def allowed(self, url: str) -> bool:
        parts = urlsplit(url)
        target = parts.path or "/"
        if parts.query:
            target += "?" + parts.query
        decisions: list[tuple[int, bool]] = []
        for group in self.selected_groups():
            for rule in group.rules:
                length = self._match_length(rule.pattern, target)
                if length is not None:
                    decisions.append((length, rule.allow))
        if not decisions:
            return True
        longest = max(length for length, _ in decisions)
        return any(allow for length, allow in decisions if length == longest)


def challenge_marker(value: bytes | str) -> str | None:
    if isinstance(value, bytes):
        sample = value[:65536].decode("utf-8", errors="ignore").lower()
    else:
        sample = value[:65536].lower()
    return next((marker for marker in CHALLENGE_MARKERS if marker in sample), None)


def terms_marker(value: str) -> str | None:
    lowered = value[:65536].lower()
    return next((marker for marker in TERMS_MARKERS if marker in lowered), None)


def parse_decimal_price(value: Any) -> Decimal:
    if isinstance(value, bool) or value is None or isinstance(value, float):
        raise ValidationError("price_not_decimal_safe")
    if isinstance(value, int):
        parsed = Decimal(value)
    elif isinstance(value, Decimal):
        parsed = value
    elif isinstance(value, str):
        text = value.strip().replace("\u00a0", " ")
        text = re.sub(r"(?i)\b(?:eur)\b", "", text).replace("€", "").strip()
        text = text.replace(" ", "")
        if re.fullmatch(r"\d{1,3}(?:\.\d{3})+,\d{1,2}", text):
            text = text.replace(".", "").replace(",", ".")
        elif re.fullmatch(r"\d+,\d{1,2}", text):
            text = text.replace(",", ".")
        elif not re.fullmatch(r"\d+(?:\.\d{1,2})?", text):
            raise ValidationError("price_malformed")
        try:
            parsed = Decimal(text)
        except InvalidOperation as exc:
            raise ValidationError("price_malformed") from exc
    else:
        raise ValidationError("price_not_decimal_safe")
    if not parsed.is_finite() or parsed <= 0:
        raise ValidationError("price_not_positive")
    return parsed


def _string(mapping: Mapping[str, Any], keys: Sequence[str]) -> tuple[str | None, str | None]:
    for key in keys:
        value = mapping.get(key)
        if isinstance(value, (str, int)) and not isinstance(value, bool):
            text = str(value).strip()
            if text:
                return text, key
    return None, None


def validate_nonpersonal_catalogue_text(value: str, field_name: str, maximum: int) -> None:
    if len(value) > maximum or any(ord(character) < 32 and character not in "\t\r\n" for character in value):
        raise ValidationError(f"{field_name}_text_invalid")
    sensitive_shapes = (
        r"(?i)https?://",
        r"(?i)C:\\Users\\",
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        r"(?i)\b(?:bearer|basic)\s+[A-Za-z0-9._~+/=-]{8,}",
    )
    if any(re.search(pattern, value) for pattern in sensitive_shapes):
        raise ValidationError(f"{field_name}_sensitive_shape")


def _mapping_walk(value: Any, pointer: str = "$", depth: int = 0) -> Iterable[tuple[str, Mapping[str, Any]]]:
    if depth > 7:
        return
    if isinstance(value, Mapping):
        yield pointer, value
        for key, child in value.items():
            if isinstance(key, str):
                yield from _mapping_walk(child, f"{pointer}.{key}", depth + 1)
    elif isinstance(value, list):
        for index, child in enumerate(value[:250]):
            yield from _mapping_walk(child, f"{pointer}[{index}]", depth + 1)


@dataclass(frozen=True)
class Candidate:
    retailer_listing_id: str
    name: str
    current_price: Decimal
    currency: str
    observed_at: str
    retailer: str
    scope: str
    context_alias: str
    source_path_class: str
    provenance: Mapping[str, str]
    unit_price: str | None = None
    promotion_text: str | None = None
    promotion_conditions: str | None = None
    promotion_dates: str | None = None
    package: str | None = None
    brand: str | None = None
    gtin: str | None = None
    online_availability: bool | None = None

    def __post_init__(self) -> None:
        if not re.fullmatch(r"[A-Za-z0-9._:-]{1,128}", self.retailer_listing_id):
            raise ValidationError("listing_identity_invalid")
        if not self.name.strip():
            raise ValidationError("candidate_name_invalid")
        validate_nonpersonal_catalogue_text(self.name, "candidate_name", 240)
        if not isinstance(self.current_price, Decimal) or self.current_price <= 0 or not self.current_price.is_finite():
            raise ValidationError("candidate_price_invalid")
        if self.currency != "EUR":
            raise ValidationError("candidate_currency_not_eur")
        parsed_time = datetime.fromisoformat(self.observed_at.replace("Z", "+00:00"))
        if parsed_time.utcoffset() != UTC.utcoffset(parsed_time):
            raise ValidationError("candidate_time_not_utc")
        if self.retailer != "Esselunga" or self.scope != "authenticated_online":
            raise ValidationError("candidate_scope_invalid")
        if self.context_alias != "operator_selected_context":
            raise ValidationError("candidate_context_alias_invalid")
        if self.source_path_class not in {"catalogue", "catalogue_listing", "catalogue_product", "rendered_catalogue"}:
            raise ValidationError("candidate_source_invalid")
        required = {"identity", "name", "current_price", "currency"}
        if set(self.provenance) != required or any(not value for value in self.provenance.values()):
            raise ValidationError("candidate_provenance_invalid")
        if self.online_availability is not None and not isinstance(self.online_availability, bool):
            raise ValidationError("candidate_availability_invalid")
        for field_name in (
            "unit_price",
            "promotion_text",
            "promotion_conditions",
            "promotion_dates",
            "package",
            "brand",
            "gtin",
        ):
            value = getattr(self, field_name)
            if value is not None:
                validate_nonpersonal_catalogue_text(value, field_name, 500)

    def evidence(self) -> dict[str, Any]:
        value = asdict(self)
        value["current_price"] = format(self.current_price, "f")
        return value


@dataclass
class BatchObservation:
    record_count: int | None = None
    page_size: int | None = None
    total_count: int | None = None
    page_number: int | None = None
    continuation_explicit: bool | None = None
    source: str | None = None


def _explicit_currency(mapping: Mapping[str, Any], price_value: Any) -> tuple[str | None, str | None]:
    value, key = _string(mapping, ("currency", "currencyCode", "priceCurrency"))
    if value is not None:
        return ("EUR" if value.upper() in {"EUR", "€"} else value.upper()), key
    if isinstance(price_value, str) and ("€" in price_value or re.search(r"(?i)\bEUR\b", price_value)):
        return "EUR", "price_literal"
    return None, None


def candidate_from_mapping(
    mapping: Mapping[str, Any], pointer: str, observed_at: datetime, source_path_class: str
) -> Candidate:
    identity, identity_key = _string(mapping, ("listingId", "productId", "productCode", "sku", "code", "id"))
    name, name_key = _string(mapping, ("name", "title", "productName"))
    price_value: Any = None
    price_key: str | None = None
    for key in ("currentPrice", "sellingPrice", "price", "finalPrice", "amount"):
        if key in mapping and not isinstance(mapping[key], Mapping):
            price_value, price_key = mapping[key], key
            break
    if isinstance(mapping.get("price"), Mapping):
        nested = mapping["price"]
        for key in ("current", "selling", "value", "amount"):
            if key in nested:
                price_value, price_key = nested[key], f"price.{key}"
                break
    currency, currency_key = _explicit_currency(mapping, price_value)
    if currency is None and isinstance(mapping.get("price"), Mapping):
        currency, nested_key = _explicit_currency(mapping["price"], price_value)
        if nested_key:
            currency_key = f"price.{nested_key}"
    if identity is None or name is None or price_key is None or currency is None:
        raise ValidationError("candidate_required_field_missing")
    optional: dict[str, Any] = {}
    optional_specs = {
        "unit_price": ("unitPrice", "referencePrice"),
        "promotion_text": ("promotionText", "promoText", "offerText"),
        "promotion_conditions": ("promotionConditions", "promoConditions"),
        "promotion_dates": ("promotionDates", "validity"),
        "package": ("package", "packageSize", "format"),
        "brand": ("brand",),
        "gtin": ("gtin", "ean"),
    }
    for output_key, input_keys in optional_specs.items():
        value, _ = _string(mapping, input_keys)
        optional[output_key] = value[:500] if value is not None else None
    availability = mapping.get("onlineAvailability")
    optional["online_availability"] = availability if isinstance(availability, bool) else None
    return Candidate(
        retailer_listing_id=identity,
        name=name,
        current_price=parse_decimal_price(price_value),
        currency=currency,
        observed_at=format_utc(observed_at),
        retailer="Esselunga",
        scope="authenticated_online",
        context_alias="operator_selected_context",
        source_path_class=source_path_class,
        provenance={
            "identity": f"{pointer}.{identity_key}",
            "name": f"{pointer}.{name_key}",
            "current_price": f"{pointer}.{price_key}",
            "currency": f"{pointer}.{currency_key}",
        },
        **optional,
    )


def observe_batch(payload: Any, source: str) -> BatchObservation:
    observation = BatchObservation(source=source)
    best_array_length: int | None = None
    for _, mapping in _mapping_walk(payload):
        for key, value in mapping.items():
            lowered = key.lower()
            if isinstance(value, list) and lowered in {"content", "items", "products", "results"}:
                length = len(value)
                if best_array_length is None or length > best_array_length:
                    best_array_length = length
            if isinstance(value, int) and not isinstance(value, bool) and value >= 0:
                if lowered in {"pagesize", "page_size", "size", "limit"} and value > 0:
                    observation.page_size = value
                elif lowered in {"totalelements", "totalcount", "total_count", "totalresults"}:
                    observation.total_count = value
                elif lowered in {"pagenumber", "page_number", "page"}:
                    observation.page_number = value
            if lowered in {"hasnext", "has_next"} and isinstance(value, bool):
                observation.continuation_explicit = value
            elif lowered in {"nextpage", "next_page", "nextcursor", "next_cursor"}:
                observation.continuation_explicit = value not in {None, "", False}
    observation.record_count = best_array_length
    return observation


def parse_catalogue_payload(
    body: bytes, observed_at: datetime, source_path_class: str
) -> tuple[list[Candidate], list[str], BatchObservation]:
    if len(body) > MAX_CATALOGUE_BODY_BYTES:
        raise StopRun("catalogue_payload_oversized")
    try:
        payload = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValidationError("catalogue_payload_malformed") from exc
    candidates: list[Candidate] = []
    rejections: list[str] = []
    seen: set[str] = set()
    for pointer, mapping in _mapping_walk(payload):
        likely = any(key in mapping for key in ("productId", "productCode", "listingId", "sku"))
        likely = likely or ("name" in mapping and any(key in mapping for key in ("currentPrice", "sellingPrice", "price")))
        if not likely:
            continue
        try:
            candidate = candidate_from_mapping(mapping, pointer, observed_at, source_path_class)
        except (ValidationError, ValueError):
            rejections.append("schema_rejected")
            continue
        if candidate.retailer_listing_id in seen:
            rejections.append("duplicate_identity")
            continue
        seen.add(candidate.retailer_listing_id)
        candidates.append(candidate)
    return candidates, rejections, observe_batch(payload, source_path_class)


def parse_rendered_card(
    identity: str | None, name: str | None, text: str, observed_at: datetime
) -> Candidate:
    if identity is None or name is None:
        raise ValidationError("rendered_candidate_identity_or_name_missing")
    price_match = re.search(r"(?<!\d)(\d{1,4}(?:[.,]\d{1,2})?)\s*(€|EUR)(?:\b|$)", text, re.IGNORECASE)
    if not price_match:
        raise ValidationError("rendered_candidate_price_missing")
    return Candidate(
        retailer_listing_id=identity.strip(),
        name=name.strip(),
        current_price=parse_decimal_price(price_match.group(1)),
        currency="EUR",
        observed_at=format_utc(observed_at),
        retailer="Esselunga",
        scope="authenticated_online",
        context_alias="operator_selected_context",
        source_path_class="rendered_catalogue",
        provenance={
            "identity": "rendered_attribute_or_product_href",
            "name": "rendered_product_heading",
            "current_price": "rendered_eur_literal",
            "currency": "rendered_eur_literal",
        },
    )


@dataclass
class RequestRecord:
    ordinal: int
    started_at: str
    descriptor: dict[str, Any]
    status: int | None = None
    content_class: str | None = None
    raw_bytes: int | None = None
    in_memory_sha256: str | None = None
    outcome: str = "dispatched"

    def evidence(self) -> dict[str, Any]:
        return asdict(self)


@dataclass
class RunLedger:
    phase: str
    authorized_requests: int
    combined_prior_requests: int = 0
    authorized_actions: int = DISCOVERY_ACTION_CAP
    authorized_pages: int = DISCOVERY_PAGE_CAP
    authorized_candidates: int = DISCOVERY_CANDIDATE_CAP
    started_at: str = field(default_factory=lambda: format_utc(utc_now()))
    requests: list[RequestRecord] = field(default_factory=list)
    blocked_attempts: list[dict[str, Any]] = field(default_factory=list)
    actions: list[dict[str, Any]] = field(default_factory=list)
    pages: list[dict[str, Any]] = field(default_factory=list)
    candidates: list[Candidate] = field(default_factory=list)
    candidate_rejections: dict[str, int] = field(default_factory=dict)
    batch_observations: list[BatchObservation] = field(default_factory=list)
    stop_reason: str | None = None
    peak_concurrency: int = 0
    active_requests: int = 0
    response_errors: int = 0
    robots_first: bool = False
    robots_sha256: str | None = None
    robots_bytes: int | None = None
    session_reused: bool | None = None
    phase_result: str = "NOT_COMPLETED"
    _request_objects: dict[int, RequestRecord] = field(default_factory=dict, repr=False)
    _candidate_ids: set[str] = field(default_factory=set, repr=False)
    _page_candidate_ids: list[set[str]] = field(default_factory=list, repr=False)
    _last_action_monotonic: float | None = field(default=None, repr=False)

    @property
    def requests_used(self) -> int:
        return len(self.requests)

    @property
    def combined_requests_used(self) -> int:
        return self.combined_prior_requests + self.requests_used

    def stop(self, reason: str) -> None:
        if self.stop_reason is None:
            self.stop_reason = reason
        raise StopRun(self.stop_reason)

    def block(self, descriptor: Mapping[str, Any], reason: str) -> None:
        self.blocked_attempts.append(
            {
                "attempted_at": format_utc(utc_now()),
                **dict(descriptor),
                "reason": reason,
            }
        )

    def authorize_request(
        self,
        request_key: int,
        url: str,
        method: str,
        resource_type: str,
        *,
        is_top_level: bool,
        operator_control: bool = False,
        active_action: str | None = None,
        robots: RobotsRules | None = None,
    ) -> RequestRecord:
        descriptor = sanitized_request_descriptor(url, method, resource_type)
        if self.stop_reason is not None:
            self.block(descriptor, "post_stop_suppressed")
            raise StopRun(self.stop_reason)
        scheme, host, _, _ = normalized_url_parts(url)
        if scheme != "https":
            self.block(descriptor, "https_required")
            self.stop("unexpected_top_level_host" if is_top_level else "request_policy_violation")
        if not is_esselunga_host(host):
            self.block(descriptor, "third_party_blocked")
            if is_top_level:
                self.stop("unexpected_top_level_host")
            raise ValidationError("third_party_pre_dispatch_block")
        if resource_type in {"image", "media", "font"}:
            self.block(descriptor, "nonessential_resource_blocked")
            raise ValidationError("nonessential_pre_dispatch_block")
        path_class = descriptor["path_class"]
        if protected_path(url):
            self.block(descriptor, "protected_path_blocked")
            self.stop("protected_or_abnormal_redirect")
        normalized_method = method.upper()
        if normalized_method not in {"GET", "HEAD", "OPTIONS", "POST"}:
            self.block(descriptor, "state_changing_method_blocked")
            self.stop("unexpected_state_changing_behavior")
        if normalized_method == "POST":
            prep_manual = self.phase == "prepare" and operator_control and path_class in {
                "authentication", "service_context", "catalogue", "first_party_other"
            }
            discovery_read = self.phase == "discover" and active_action in {
                "catalogue_navigation", "pagination"
            } and path_class in {"catalogue", "catalogue_listing", "catalogue_product"}
            if not (prep_manual or discovery_read):
                self.block(descriptor, "unexpected_post_blocked")
                self.stop("unexpected_state_changing_behavior")
        if self.requests_used >= self.authorized_requests:
            self.block(descriptor, "phase_request_budget")
            self.stop("request_budget_exhausted")
        if self.combined_requests_used >= COMBINED_REQUEST_CAP:
            self.block(descriptor, "combined_request_budget")
            self.stop("combined_request_budget_exhausted")
        if self.requests_used == 0:
            if path_class != "robots" or normalized_method != "GET":
                self.block(descriptor, "robots_must_be_first")
                self.stop("robots_not_first")
            self.robots_first = True
        elif path_class != "robots" and not operator_control:
            if robots is None:
                self.block(descriptor, "robots_not_loaded")
                if is_top_level:
                    self.stop("robots_not_loaded")
                raise ValidationError("robots_evaluation_pending")
            if not robots.allowed(url):
                self.block(descriptor, "robots_disallow")
                self.stop("robots_disallow")
        record = RequestRecord(
            ordinal=self.requests_used + 1,
            started_at=format_utc(utc_now()),
            descriptor=descriptor,
        )
        self.requests.append(record)
        self._request_objects[request_key] = record
        self.active_requests += 1
        self.peak_concurrency = max(self.peak_concurrency, self.active_requests)
        return record

    def finish_request(self, request_key: int, *, failed: bool = False) -> None:
        if request_key in self._request_objects:
            record = self._request_objects.pop(request_key)
            self.active_requests = max(0, self.active_requests - 1)
            if failed:
                record.outcome = "failed"
                self.response_errors += 1
                if self.stop_reason is None:
                    self.stop_reason = "transport_or_browser_failure"

    def record_response(
        self,
        request_key: int,
        status: int,
        *,
        body: bytes | None = None,
        content_class: str | None = None,
    ) -> None:
        record = self._request_objects.get(request_key)
        if record is None:
            return
        prior_status = record.status
        record.status = status
        record.content_class = content_class
        if body is not None:
            record.raw_bytes = len(body)
            record.in_memory_sha256 = sha256_bytes(body)
        if status in {401, 403, 429}:
            self.stop(f"http_{status}")
        if status >= 400 and prior_status is None:
            self.response_errors += 1
        if body is not None and challenge_marker(body):
            self.stop("challenge_or_access_denial")
        if self.requests_used >= ABNORMAL_MIN_REQUESTS:
            ratio = Decimal(self.response_errors) / Decimal(self.requests_used)
            if self.response_errors >= ABNORMAL_ERROR_COUNT and ratio >= ABNORMAL_ERROR_RATIO:
                self.stop("abnormal_response_rate")

    def add_action(self, kind: str, monotonic_now: float) -> None:
        if self.stop_reason is not None:
            raise StopRun(self.stop_reason)
        if len(self.actions) >= self.authorized_actions:
            self.stop("action_budget_exhausted")
        if self._last_action_monotonic is not None:
            interval = monotonic_now - self._last_action_monotonic
            if interval < ACTION_INTERVAL_SECONDS:
                self.stop("action_pacing_violation")
        else:
            interval = None
        self.actions.append(
            {
                "ordinal": len(self.actions) + 1,
                "kind": kind,
                "started_at": format_utc(utc_now()),
                "seconds_since_prior_action": None if interval is None else round(interval, 6),
            }
        )
        self._last_action_monotonic = monotonic_now

    def add_page(self, source: str, identities: Iterable[str]) -> None:
        if len(self.pages) >= self.authorized_pages:
            self.stop("page_budget_exhausted")
        identity_set = set(identities)
        self.pages.append(
            {
                "ordinal": len(self.pages) + 1,
                "source": source,
                "candidate_count": len(identity_set),
            }
        )
        self._page_candidate_ids.append(identity_set)

    def add_candidate(self, candidate: Candidate) -> bool:
        if candidate.retailer_listing_id in self._candidate_ids:
            self.candidate_rejections["duplicate_identity"] = self.candidate_rejections.get("duplicate_identity", 0) + 1
            return False
        if len(self.candidates) >= self.authorized_candidates:
            self.stop("candidate_budget_exhausted")
        self._candidate_ids.add(candidate.retailer_listing_id)
        self.candidates.append(candidate)
        return True

    def add_rejections(self, reasons: Iterable[str]) -> None:
        for reason in reasons:
            self.candidate_rejections[reason] = self.candidate_rejections.get(reason, 0) + 1

    def pagination_evidence(self) -> dict[str, Any]:
        if len(self._page_candidate_ids) < 2:
            return {"second_page_observed": False, "advanced_without_duplication": None}
        first, second = self._page_candidate_ids[0], self._page_candidate_ids[1]
        return {
            "second_page_observed": True,
            "advanced_without_duplication": bool(first and second and first.isdisjoint(second)),
        }


def classify_source_result(ledger: RunLedger) -> str:
    if ledger.stop_reason in PROTECTION_STOPS:
        return "BLOCKED_BY_PROTECTION"
    if ledger.phase == "prepare":
        return "NOT_FEASIBLE"
    if ledger.session_reused is False or ledger.stop_reason == "login_required_during_discovery":
        return "REAUTH_REQUIRED"
    valid = len(ledger.candidates)
    pagination = ledger.pagination_evidence()
    estimate = weekly_request_estimate(ledger)
    coherent = len({candidate.context_alias for candidate in ledger.candidates}) <= 1
    batch = any(
        observation.record_count is not None and observation.record_count > 1
        for observation in ledger.batch_observations
    )
    if (
        valid >= 10
        and ledger.session_reused is True
        and coherent
        and batch
        and pagination["advanced_without_duplication"] is True
        and estimate["value"] != "unknown"
    ):
        return "AUTHENTICATED_BATCH_CANDIDATE"
    if valid >= 1:
        return "AUTHENTICATED_PARTIAL"
    if ledger.stop_reason is not None or ledger.phase_result != "DISCOVERY_COMPLETED":
        return "BLOCKED_BY_PROTECTION"
    return "NOT_FEASIBLE"


def weekly_request_estimate(ledger: RunLedger) -> dict[str, Any]:
    totals = [item.total_count for item in ledger.batch_observations if item.total_count is not None]
    sizes = [item.page_size for item in ledger.batch_observations if item.page_size]
    pagination = ledger.pagination_evidence()
    if not totals or not sizes or pagination["advanced_without_duplication"] is not True:
        return {
            "value": "unknown",
            "formula": None,
            "inputs": {},
            "assumptions": ["No extrapolation without explicit total, page size, and advancing second page."],
            "uncertainty": "high",
        }
    total = max(totals)
    page_size = max(sizes)
    pages = math.ceil(total / page_size)
    shell = sum(1 for request in ledger.requests if request.descriptor["path_class"] in {"landing", "static_asset", "first_party_other"})
    catalogue_requests = sum(1 for request in ledger.requests if request.descriptor["path_class"].startswith("catalogue"))
    observed_pages = max(1, len(ledger.pages))
    per_page = max(1, math.ceil(catalogue_requests / observed_pages))
    estimate = shell + pages * per_page
    return {
        "value": estimate,
        "formula": "initial_shell_requests + ceil(total_count / page_size) * observed_catalogue_requests_per_page",
        "inputs": {
            "initial_shell_requests": shell,
            "total_count": total,
            "page_size": page_size,
            "catalogue_pages": pages,
            "observed_catalogue_requests_per_page": per_page,
        },
        "assumptions": [
            "The explicit total and page size remain stable for one selected authenticated online context.",
            "Each later page costs the observed rounded-up catalogue-request rate.",
            "The estimate excludes retries, login, context changes, images, media, fonts, and scheduled repetition.",
        ],
        "uncertainty": "high; bounded sample only",
    }


@dataclass(frozen=True)
class PhaseConfig:
    phase: str
    max_requests: int
    max_actions: int = DISCOVERY_ACTION_CAP
    max_pages: int = DISCOVERY_PAGE_CAP
    max_candidates: int = DISCOVERY_CANDIDATE_CAP

    def validate(self) -> None:
        if self.phase not in PHASE_REQUEST_CAPS:
            raise ValidationError("invalid_phase")
        if not 1 <= self.max_requests <= PHASE_REQUEST_CAPS[self.phase]:
            raise ValidationError("request_limit_invalid")
        if self.phase == "discover":
            if not 1 <= self.max_actions <= DISCOVERY_ACTION_CAP:
                raise ValidationError("action_limit_invalid")
            if not 1 <= self.max_pages <= DISCOVERY_PAGE_CAP:
                raise ValidationError("page_limit_invalid")
            if not 1 <= self.max_candidates <= DISCOVERY_CANDIDATE_CAP:
                raise ValidationError("candidate_limit_invalid")


def ensure_live_gate(environ: Mapping[str, str] | None = None) -> None:
    source = os.environ if environ is None else environ
    if source.get(LIVE_GATE_NAME) != LIVE_GATE_VALUE:
        raise ValidationError("live_gate_refused")


def browser_file_version(path: Path) -> str:
    if not path.is_file():
        raise ValidationError("installed_browser_missing")
    try:
        import ctypes
        from ctypes import wintypes
    except ImportError as exc:
        raise ValidationError("browser_version_unavailable") from exc
    size = ctypes.windll.version.GetFileVersionInfoSizeW(str(path), None)
    if not size:
        raise ValidationError("browser_version_unavailable")
    data = ctypes.create_string_buffer(size)
    if not ctypes.windll.version.GetFileVersionInfoW(str(path), 0, size, data):
        raise ValidationError("browser_version_unavailable")
    pointer = ctypes.c_void_p()
    length = wintypes.UINT()
    if not ctypes.windll.version.VerQueryValueW(data, "\\", ctypes.byref(pointer), ctypes.byref(length)):
        raise ValidationError("browser_version_unavailable")
    words = ctypes.cast(pointer, ctypes.POINTER(wintypes.DWORD * 13)).contents
    ms, ls = words[2], words[3]
    return f"{ms >> 16}.{ms & 0xffff}.{ls >> 16}.{ls & 0xffff}"


class BrowserAdapter(Protocol):
    def run(self, config: PhaseConfig, ledger: RunLedger, paths: RuntimePaths) -> None: ...


def content_class_from_bytes(body: bytes) -> str:
    stripped = body.lstrip()[:32].lower()
    if stripped.startswith((b"{", b"[")):
        return "json"
    if stripped.startswith((b"<!doctype html", b"<html")):
        return "html"
    if stripped:
        return "other"
    return "empty"


class PlaywrightBrowserAdapter:
    """Real browser implementation. Imported only inside a gated live run."""

    def __init__(self, edge_path: Path, browser_version: str) -> None:
        self.edge_path = edge_path
        self.browser_version = browser_version

    @staticmethod
    def _playwright() -> Any:
        try:
            from playwright.sync_api import sync_playwright
        except ImportError as exc:
            raise DependencyUnavailable("playwright_1_62_0_unavailable") from exc
        return sync_playwright

    def run(self, config: PhaseConfig, ledger: RunLedger, paths: RuntimePaths) -> None:
        sync_playwright = self._playwright()
        robots: RobotsRules | None = None
        active_action: str | None = None
        operator_control = False
        run_started = time.monotonic()
        context: Any = None
        page: Any = None

        def time_guard() -> None:
            if time.monotonic() - run_started > PHASE_TIME_CAPS[config.phase]:
                ledger.stop("time_budget_exhausted")

        def set_active_action(value: str | None) -> None:
            nonlocal active_action
            active_action = value

        def is_top_level(request: Any) -> bool:
            try:
                return request.is_navigation_request() and request.frame == page.main_frame
            except Exception:
                return False

        def route_handler(route: Any, request: Any) -> None:
            nonlocal robots, active_action, operator_control
            time_guard()
            url = request.url
            if not url.lower().startswith(("http://", "https://")):
                route.continue_()
                return
            try:
                ledger.authorize_request(
                    id(request),
                    url,
                    request.method,
                    request.resource_type,
                    is_top_level=is_top_level(request),
                    operator_control=operator_control,
                    active_action=active_action,
                    robots=robots,
                )
            except ValidationError:
                route.abort("blockedbyclient")
                return
            except StopRun:
                route.abort("blockedbyclient")
                return
            route.continue_()

        def response_handler(response: Any) -> None:
            nonlocal robots
            request = response.request
            key = id(request)
            record = ledger._request_objects.get(key)
            if record is None:
                return
            if ledger.stop_reason is not None:
                return
            try:
                ledger.record_response(key, response.status)
            except StopRun:
                return
            if record.descriptor["path_class"] == "robots":
                return
            if config.phase != "discover":
                return
            if record.descriptor["resource_class"] not in {"xhr", "fetch"}:
                return
            if not record.descriptor["path_class"].startswith("catalogue"):
                return
            try:
                body = response.body()
                content_class = content_class_from_bytes(body)
                ledger.record_response(key, response.status, body=body, content_class=content_class)
                if content_class != "json":
                    return
                candidates, rejections, batch = parse_catalogue_payload(
                    body, utc_now(), record.descriptor["path_class"]
                )
                ledger.add_rejections(rejections)
                ledger.batch_observations.append(batch)
                for candidate in candidates:
                    ledger.add_candidate(candidate)
            except StopRun as exc:
                if ledger.stop_reason is None:
                    ledger.stop_reason = str(exc)
                return
            except ValidationError:
                ledger.add_rejections(["response_parse_failure"])
                if ledger.stop_reason is None:
                    ledger.stop_reason = "malformed_catalogue_response"
            except Exception:
                if ledger.stop_reason is None:
                    ledger.stop_reason = "browser_or_transport_failure"

        def finished_handler(request: Any) -> None:
            ledger.finish_request(id(request))

        def failed_handler(request: Any) -> None:
            ledger.finish_request(id(request), failed=True)

        try:
            with sync_playwright() as playwright:
                context = playwright.chromium.launch_persistent_context(
                    user_data_dir=str(paths.profile),
                    executable_path=str(self.edge_path),
                    headless=config.phase == "discover",
                    user_agent=browser_user_agent(self.browser_version),
                    service_workers="block",
                    accept_downloads=False,
                    args=[
                        "--disable-background-networking",
                        "--disable-component-update",
                        "--disable-default-apps",
                        "--disable-domain-reliability",
                        "--disable-sync",
                        "--metrics-recording-only",
                        "--no-first-run",
                        "--safebrowsing-disable-auto-update",
                    ],
                )
                pages = context.pages
                page = pages[0] if pages else context.new_page()
                context.route("**/*", route_handler)
                context.on("response", response_handler)
                context.on("requestfinished", finished_handler)
                context.on("requestfailed", failed_handler)
                robots_response = page.goto(ROBOTS_URL, wait_until="domcontentloaded", timeout=30000)
                if ledger.stop_reason:
                    raise StopRun(ledger.stop_reason)
                if robots_response is None or robots_response.status != 200:
                    ledger.stop("robots_unavailable_or_abnormal")
                robots_body = robots_response.body()
                if len(robots_body) > MAX_ROBOTS_BYTES or challenge_marker(robots_body):
                    ledger.stop("robots_unavailable_or_abnormal")
                record = ledger.requests[0]
                record.status = robots_response.status
                record.content_class = "text"
                record.raw_bytes = len(robots_body)
                record.in_memory_sha256 = sha256_bytes(robots_body)
                ledger.robots_sha256 = record.in_memory_sha256
                ledger.robots_bytes = len(robots_body)
                robots = RobotsRules(robots_body)
                if not robots.allowed(CATALOGUE_URL):
                    ledger.stop("robots_disallow")
                if config.phase == "prepare":
                    page.goto(CATALOGUE_URL, wait_until="domcontentloaded", timeout=45000)
                    operator_control = True
                    self._wait_for_operator(page, ledger, time_guard)
                    ledger.phase_result = "PREPARED"
                    ledger.session_reused = None
                else:
                    page.goto(CATALOGUE_URL, wait_until="domcontentloaded", timeout=45000)
                    page.wait_for_timeout(2000)
                    self._verify_discovery_session(page, ledger)
                    ledger.session_reused = True
                    self._discover(page, ledger, config, lambda: robots, time_guard, set_active_action)
                    ledger.phase_result = "DISCOVERY_COMPLETED"
        except StopRun as exc:
            if ledger.stop_reason is None:
                ledger.stop_reason = str(exc)
        except Exception:
            if ledger.stop_reason is None:
                ledger.stop_reason = "browser_or_transport_failure"
        finally:
            if context is not None:
                try:
                    context.close()
                except Exception:
                    pass

    @staticmethod
    def _wait_for_operator(page: Any, ledger: RunLedger, time_guard: Callable[[], None]) -> None:
        # The terminal instruction contains no account datum.  Closing the browser
        # is the operator's only completion signal, so no secret can enter stdin.
        print("A dedicated browser window is open. Complete login/2FA and select your existing service context manually. Close the window only on the non-personal supermarket catalogue surface.")
        last_safe_catalogue = False
        while True:
            if ledger.stop_reason is not None:
                raise StopRun(ledger.stop_reason)
            if page.is_closed():
                break
            time_guard()
            try:
                current_url = page.url
                path_class = classify_path(current_url) if current_url.startswith("http") else "other"
                last_safe_catalogue = False
                if path_class == "protected":
                    ledger.stop("profile_or_address_mutation_required")
                if path_class in {"catalogue", "catalogue_listing", "catalogue_product"}:
                    password_visible = page.locator("input[type='password']:visible").count() > 0
                    last_safe_catalogue = not password_visible
                terms_visible = any(
                    PlaywrightBrowserAdapter._any_visible(page.get_by_text(marker, exact=False))
                    for marker in TERMS_MARKERS
                )
                if terms_visible:
                    ledger.stop("new_terms_required")
                if any(
                    PlaywrightBrowserAdapter._any_visible(page.get_by_text(marker, exact=False))
                    for marker in CHALLENGE_MARKERS
                ):
                    ledger.stop("challenge_or_access_denial")
            except StopRun:
                raise
            except Exception:
                if page.is_closed():
                    break
            if not page.is_closed():
                page.wait_for_timeout(500)
        if not last_safe_catalogue:
            ledger.stop("authenticated_catalogue_not_established")

    @staticmethod
    def _verify_discovery_session(page: Any, ledger: RunLedger) -> None:
        try:
            current = page.url
            path_class = classify_path(current)
            password_visible = page.locator("input[type='password']:visible").count() > 0
            auth_visible = PlaywrightBrowserAdapter._any_visible(
                page.get_by_text(re.compile(r"^(accedi|login)$", re.IGNORECASE))
            )
            if path_class == "authentication" or password_visible or auth_visible:
                ledger.session_reused = False
                ledger.stop("login_required_during_discovery")
            if path_class == "protected":
                ledger.stop("profile_or_address_mutation_required")
            if any(
                PlaywrightBrowserAdapter._any_visible(page.get_by_text(marker, exact=False))
                for marker in TERMS_MARKERS
            ):
                ledger.stop("new_terms_required")
            if any(
                PlaywrightBrowserAdapter._any_visible(page.get_by_text(marker, exact=False))
                for marker in CHALLENGE_MARKERS
            ):
                ledger.stop("challenge_or_access_denial")
        except StopRun:
            raise
        except Exception:
            ledger.stop("browser_or_transport_failure")

    @staticmethod
    def _discover(
        page: Any,
        ledger: RunLedger,
        config: PhaseConfig,
        robots_getter: Callable[[], RobotsRules | None],
        time_guard: Callable[[], None],
        set_action: Callable[[str | None], None],
    ) -> None:
        del robots_getter
        previous_action = time.monotonic() - ACTION_INTERVAL_SECONDS
        observed_page_keys: set[str] = set()
        while len(ledger.actions) < config.max_actions and len(ledger.candidates) < config.max_candidates:
            time_guard()
            wait = ACTION_INTERVAL_SECONDS - (time.monotonic() - previous_action)
            if wait > 0:
                page.wait_for_timeout(int(math.ceil(wait * 1000)))
            target, kind = PlaywrightBrowserAdapter._next_safe_control(page, observed_page_keys)
            if target is None:
                break
            now = time.monotonic()
            ledger.add_action(kind, now)
            previous_action = now
            candidates_before_action = set(ledger._candidate_ids)
            set_action(kind)
            try:
                target.click(timeout=15000)
                page.wait_for_timeout(2000)
            finally:
                set_action(None)
            if ledger.stop_reason:
                raise StopRun(ledger.stop_reason)
            PlaywrightBrowserAdapter._verify_discovery_session(page, ledger)
            page_key = sha256_bytes(page.url.split("#", 1)[0].encode("utf-8"))
            if page_key not in observed_page_keys:
                cards = PlaywrightBrowserAdapter._rendered_candidates(page)
                for candidate in cards:
                    if len(ledger.candidates) >= config.max_candidates:
                        break
                    ledger.add_candidate(candidate)
                new_ids = ledger._candidate_ids - candidates_before_action
                ledger.add_page("ordinary_catalogue_ui", new_ids)
                observed_page_keys.add(page_key)
                if len(ledger.pages) >= config.max_pages:
                    break

    @staticmethod
    def _next_safe_control(page: Any, observed: set[str]) -> tuple[Any | None, str]:
        next_patterns = re.compile(r"^(avanti|successiva|next|>)$", re.IGNORECASE)
        for selector in (
            "[class*='pagin'] button:visible",
            "[class*='pagin'] a:visible",
            "nav[aria-label*='pagin'] button:visible",
            "nav[aria-label*='pagin'] a:visible",
            "a[rel='next']:visible",
        ):
            controls = page.locator(selector)
            for index in range(min(controls.count(), 100)):
                control = controls.nth(index)
                try:
                    text = control.inner_text(timeout=300).strip()
                    aria = (control.get_attribute("aria-label") or "").strip()
                    if next_patterns.search(text) or re.search(r"next|avanti|successiv", aria, re.IGNORECASE):
                        if not control.is_disabled():
                            return control, "pagination"
                except Exception:
                    continue
        links = page.locator("a[href]:visible")
        for index in range(min(links.count(), 200)):
            link = links.nth(index)
            try:
                href = link.get_attribute("href")
                if not href:
                    continue
                absolute = urljoin(page.url, href)
                scheme, host, _, query_names = normalized_url_parts(absolute)
                path_class = classify_path(absolute)
                control_key = sha256_bytes(absolute.split("#", 1)[0].encode("utf-8"))
                if (
                    scheme == "https"
                    and is_esselunga_host(host)
                    and path_class in {"catalogue", "catalogue_listing"}
                    and not any(name in SENSITIVE_QUERY_NAMES for name in query_names)
                    and control_key not in observed
                ):
                    return link, "catalogue_navigation"
            except Exception:
                continue
        return None, "catalogue_navigation"

    @staticmethod
    def _any_visible(locator: Any) -> bool:
        for index in range(min(locator.count(), 20)):
            try:
                if locator.nth(index).is_visible():
                    return True
            except Exception:
                continue
        return False

    @staticmethod
    def _rendered_candidates(page: Any) -> list[Candidate]:
        selectors = (
            "[data-testid*='product']:visible",
            "[data-product-id]:visible",
            "[class*='product-card']:visible",
            "[class*='productCard']:visible",
            "article:visible",
        )
        candidates: list[Candidate] = []
        seen: set[str] = set()
        for selector in selectors:
            cards = page.locator(selector)
            for index in range(min(cards.count(), DISCOVERY_CANDIDATE_CAP)):
                card = cards.nth(index)
                try:
                    text = card.inner_text(timeout=500)[:1000]
                    identity = None
                    for attribute in ("data-product-id", "data-id", "id"):
                        value = card.get_attribute(attribute)
                        if value and re.fullmatch(r"[A-Za-z0-9._:-]{1,128}", value):
                            identity = value
                            break
                    link = card.locator("a[href*='product'], a[href*='prodot']").first
                    if identity is None and link.count():
                        href = link.get_attribute("href") or ""
                        match = re.search(r"(?:product|prodot)[^A-Za-z0-9]+([A-Za-z0-9._:-]{1,128})", href, re.IGNORECASE)
                        if match:
                            identity = match.group(1)
                    name_locator = card.locator("h1, h2, h3, h4, [data-testid*='name'], [class*='name'], a").first
                    name = name_locator.inner_text(timeout=300).strip() if name_locator.count() else None
                    candidate = parse_rendered_card(identity, name, text, utc_now())
                    if candidate.retailer_listing_id not in seen:
                        seen.add(candidate.retailer_listing_id)
                        candidates.append(candidate)
                except Exception:
                    continue
            if candidates:
                break
        return candidates


class SyntheticBrowserAdapter:
    """Deterministic in-memory adapter used by offline replay and tests."""

    def __init__(self, scenario: str = "ordinary") -> None:
        self.scenario = scenario
        self.constructed = True

    def run(self, config: PhaseConfig, ledger: RunLedger, paths: RuntimePaths) -> None:
        del paths
        robots_body = b"User-agent: FoodManager\nAllow: /commerce/nav/supermercato\nDisallow: /commerce/nav/authentication\n"
        robots = RobotsRules(robots_body)
        ledger.authorize_request(1, ROBOTS_URL, "GET", "document", is_top_level=True)
        ledger.record_response(1, 200, body=robots_body, content_class="text")
        ledger.finish_request(1)
        ledger.robots_sha256 = sha256_bytes(robots_body)
        ledger.robots_bytes = len(robots_body)
        if self.scenario == "robots_disallow":
            ledger.stop_reason = "robots_disallow"
            return
        if config.phase == "prepare":
            ledger.authorize_request(2, CATALOGUE_URL, "GET", "document", is_top_level=True, operator_control=True, robots=robots)
            ledger.record_response(2, 200)
            ledger.finish_request(2)
            ledger.phase_result = "PREPARED"
            return
        ledger.session_reused = self.scenario != "reauth"
        if self.scenario == "reauth":
            ledger.stop_reason = "login_required_during_discovery"
            return
        payloads = [
            {
                "content": [
                    {"productId": f"SYN-{page}-{index}", "name": f"Synthetic item {page}-{index}", "currentPrice": f"{index + 1},25 €"}
                    for index in range(10)
                ],
                "pageSize": 10,
                "totalElements": 25,
                "pageNumber": page,
                "hasNext": page == 0,
            }
            for page in range(2)
        ]
        for page_number, payload in enumerate(payloads):
            action_time = 10.0 + page_number * ACTION_INTERVAL_SECONDS
            ledger.add_action("catalogue_navigation" if page_number == 0 else "pagination", action_time)
            key = page_number + 2
            url = f"https://spesaonline.esselunga.it/commerce/catalogue/category?page={page_number}"
            ledger.authorize_request(key, url, "GET", "xhr", is_top_level=False, active_action=ledger.actions[-1]["kind"], robots=robots)
            body = json.dumps(payload, separators=(",", ":")).encode("utf-8")
            ledger.record_response(key, 200, body=body, content_class="json")
            candidates, rejections, batch = parse_catalogue_payload(body, utc_now(), "catalogue_listing")
            ledger.add_rejections(rejections)
            ledger.batch_observations.append(batch)
            ids: list[str] = []
            for candidate in candidates:
                if ledger.add_candidate(candidate):
                    ids.append(candidate.retailer_listing_id)
            ledger.add_page("synthetic_catalogue_ui", ids)
            ledger.finish_request(key)
        ledger.phase_result = "DISCOVERY_COMPLETED"


def phase_manifest(
    config: PhaseConfig,
    ledger: RunLedger,
    browser_version: str,
    dependency_version: str,
) -> dict[str, Any]:
    result = classify_source_result(ledger) if config.phase == "discover" else None
    return {
        "schema_version": 1,
        "step_id": STEP_ID,
        "phase": config.phase,
        "phase_result": ledger.phase_result,
        "source_result": result,
        "started_at": ledger.started_at,
        "finished_at": format_utc(utc_now()),
        "parser_version": PARSER_VERSION,
        "runtime": {
            "python": sys.version.split()[0],
            "playwright": dependency_version,
            "browser": "Microsoft Edge",
            "browser_version": browser_version,
            "user_agent": sanitized_user_agent(browser_version),
            "profile": "external_dedicated_profile",
        },
        "budgets": {
            "requests_authorized": config.max_requests,
            "requests_used": ledger.requests_used,
            "blocked_attempts": len(ledger.blocked_attempts),
            "combined_prior_requests": ledger.combined_prior_requests,
            "combined_requests_used": ledger.combined_requests_used,
            "combined_ceiling": COMBINED_REQUEST_CAP,
            "actions_authorized": config.max_actions if config.phase == "discover" else 0,
            "actions_used": len(ledger.actions),
            "pages_authorized": config.max_pages if config.phase == "discover" else 0,
            "pages_used": len(ledger.pages),
            "candidates_authorized": config.max_candidates if config.phase == "discover" else 0,
            "candidates_used": len(ledger.candidates),
            "time_seconds_authorized": PHASE_TIME_CAPS[config.phase],
            "peak_passive_request_concurrency": ledger.peak_concurrency,
        },
        "robots": {
            "first_in_scope_request": ledger.robots_first,
            "raw_bytes": ledger.robots_bytes,
            "in_memory_sha256": ledger.robots_sha256,
            "policy_note": "Non-disallow is not permission or a reuse right.",
        },
        "session": {
            "browser_managed_state_only": True,
            "operator_authentication_only": True,
            "session_reused": ledger.session_reused,
            "context_alias": "operator_selected_context" if config.phase == "discover" else None,
        },
        "requests": [item.evidence() for item in ledger.requests],
        "blocked_request_attempts": ledger.blocked_attempts,
        "actions": ledger.actions,
        "pages": ledger.pages,
        "candidates": [item.evidence() for item in ledger.candidates[:DISCOVERY_CANDIDATE_CAP]],
        "candidate_rejections": ledger.candidate_rejections,
        "batch_observations": [asdict(item) for item in ledger.batch_observations],
        "pagination": ledger.pagination_evidence(),
        "weekly_request_estimate": weekly_request_estimate(ledger),
        "stop_reason": ledger.stop_reason,
        "retries": 0,
        "retention": {
            "raw_authenticated_bodies": 0,
            "html_har_trace_video_screenshot": 0,
            "headers_or_request_bodies": 0,
            "session_or_account_values": 0,
            "profile_traversed_or_exported": False,
        },
        "direct_monetary_cost_eur": "0.00",
    }


def execute_phase(
    config: PhaseConfig,
    paths: RuntimePaths,
    adapter: BrowserAdapter,
    *,
    browser_version: str,
    dependency_version: str,
    create_evidence: bool = True,
) -> tuple[RunLedger, dict[str, Any]]:
    config.validate()
    paths = validate_runtime_paths(paths)  # unconditional, including injected adapters (A-012)
    validate_phase_ownership(paths, config.phase)
    if create_evidence:
        paths.evidence.mkdir(parents=True, exist_ok=True)
        marker = paths.evidence / f"{config.phase}-invocation.json"
        atomic_json(
            marker,
            {
                "step_id": STEP_ID,
                "phase": config.phase,
                "invoked_at": format_utc(utc_now()),
                "one_use": True,
                "requests_authorized": config.max_requests,
            },
        )
        if config.phase == "prepare":
            paths.profile.parent.mkdir(parents=True, exist_ok=True)
    prior = 0
    if config.phase == "discover":
        prepared = read_json_object(paths.evidence / "prepare-manifest.json")
        prior = int(prepared.get("budgets", {}).get("requests_used", 0))
        if prior < 0 or prior > PHASE_REQUEST_CAPS["prepare"]:
            raise ValidationError("prepare_request_count_invalid")
    ledger = RunLedger(
        config.phase,
        config.max_requests,
        combined_prior_requests=prior,
        authorized_actions=config.max_actions,
        authorized_pages=config.max_pages,
        authorized_candidates=config.max_candidates,
    )
    try:
        adapter.run(config, ledger, paths)
    except StopRun:
        pass
    except ExperimentError as exc:
        if ledger.stop_reason is None:
            ledger.stop_reason = str(exc)
    manifest = phase_manifest(config, ledger, browser_version, dependency_version)
    if create_evidence:
        atomic_json(paths.evidence / f"{config.phase}-manifest.json", manifest)
        if config.phase == "discover":
            atomic_json(
                paths.evidence / "discover-result.json",
                {
                    "step_id": STEP_ID,
                    "source_result": manifest["source_result"],
                    "session_reused": ledger.session_reused,
                    "requests_used": ledger.requests_used,
                    "actions_used": len(ledger.actions),
                    "pages_used": len(ledger.pages),
                    "candidates_used": len(ledger.candidates),
                    "stop_reason": ledger.stop_reason,
                    "weekly_request_estimate": manifest["weekly_request_estimate"],
                    "direct_monetary_cost_eur": "0.00",
                },
            )
    return ledger, manifest


def offline_replay() -> dict[str, Any]:
    ledger = RunLedger("discover", 250)
    robots_body = b"User-agent: FoodManager\nAllow: /commerce/nav/supermercato\n"
    robots = RobotsRules(robots_body)
    ledger.authorize_request(1, ROBOTS_URL, "GET", "document", is_top_level=True)
    ledger.record_response(1, 200, body=robots_body, content_class="text")
    ledger.finish_request(1)
    ledger.robots_sha256 = sha256_bytes(robots_body)
    ledger.robots_bytes = len(robots_body)
    adapter = SyntheticBrowserAdapter("ordinary")
    # Reuse the deterministic adapter logic after resetting to avoid filesystem
    # and ownership side effects in default offline mode.
    ledger = RunLedger("discover", 250)
    dummy = RuntimePaths(Path("."), Path("."), Path("."), Path("."), Path("."))
    adapter.run(PhaseConfig("discover", 250), ledger, dummy)
    return {
        "mode": "offline",
        "parser_version": PARSER_VERSION,
        "source_result": classify_source_result(ledger),
        "requests_used": ledger.requests_used,
        "actions_used": len(ledger.actions),
        "pages_used": len(ledger.pages),
        "candidates_used": len(ledger.candidates),
        "pagination": ledger.pagination_evidence(),
        "weekly_request_estimate": weekly_request_estimate(ledger),
        "network_requests": 0,
        "browser_launches": 0,
    }


def installed_edge_path() -> Path:
    candidates = (
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise ValidationError("installed_edge_missing")


def playwright_version() -> str:
    try:
        from importlib.metadata import version

        observed = version("playwright")
    except Exception as exc:
        raise DependencyUnavailable("playwright_1_62_0_unavailable") from exc
    if observed != "1.62.0":
        raise DependencyUnavailable("playwright_version_not_exact")
    return observed


def positive_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError("must be an integer") from exc
    if parsed <= 0:
        raise argparse.ArgumentTypeError("must be positive")
    return parsed


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument("--offline", action="store_true", help="run deterministic network-free replay")
    modes.add_argument("--prepare-profile", action="store_true", help="one headful operator-controlled preparation")
    modes.add_argument("--discover", action="store_true", help="one bounded headless discovery")
    parser.add_argument("--max-requests", type=positive_int)
    parser.add_argument("--max-actions", type=positive_int, default=DISCOVERY_ACTION_CAP)
    parser.add_argument("--max-pages", type=positive_int, default=DISCOVERY_PAGE_CAP)
    parser.add_argument("--max-candidates", type=positive_int, default=DISCOVERY_CANDIDATE_CAP)
    parser.add_argument(
        "--output-root",
        default=str(Path(".local") / "esselunga-step-00-07-01"),
        help="must resolve to the exact Step 0.7 local evidence root",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if args.offline:
        print(json.dumps(offline_replay(), sort_keys=True))
        return 0
    try:
        # Gate refusal precedes path inspection, directory creation, dependency
        # import, browser construction, and invocation-marker creation.
        ensure_live_gate()
        phase = "prepare" if args.prepare_profile else "discover"
        max_requests = args.max_requests or PHASE_REQUEST_CAPS[phase]
        config = PhaseConfig(phase, max_requests, args.max_actions, args.max_pages, args.max_candidates)
        config.validate()
        paths = validate_runtime_paths(RuntimePaths.default(args.output_root))
        validate_phase_ownership(paths, phase)
        dependency_version = playwright_version()
        edge_path = installed_edge_path()
        browser_version = browser_file_version(edge_path)
        adapter = PlaywrightBrowserAdapter(edge_path, browser_version)
        _, manifest = execute_phase(
            config,
            paths,
            adapter,
            browser_version=browser_version,
            dependency_version=dependency_version,
        )
        print(
            json.dumps(
                {
                    "phase": phase,
                    "phase_result": manifest["phase_result"],
                    "source_result": manifest["source_result"],
                    "requests_used": manifest["budgets"]["requests_used"],
                    "blocked_attempts": manifest["budgets"]["blocked_attempts"],
                    "actions_used": manifest["budgets"]["actions_used"],
                    "pages_used": manifest["budgets"]["pages_used"],
                    "candidates_used": manifest["budgets"]["candidates_used"],
                    "stop_reason": manifest["stop_reason"],
                },
                sort_keys=True,
            )
        )
        return 0 if manifest["stop_reason"] is None else 2
    except ExperimentError as exc:
        print(json.dumps({"error": str(exc)}, sort_keys=True), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
