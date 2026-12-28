from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from decimal import Decimal
import io
import json
import os
from pathlib import Path
import socket
import tempfile
import unittest
from unittest import mock

from experiments.esselunga import displayable_detail_followup as followup


ALLOW_ALL = b"User-agent: *\nAllow: /\n"
FIXED_TIME = datetime(2026, 9, 8, 10, 0, tzinfo=timezone.utc)
SYNTHETIC_EVIDENCE = [
    {
        "relative_path": "synthetic-prior-manifest.json",
        "sha256": "0" * 64,
        "first_five_product_codes": list(followup.FIXED_CODES),
    }
]


class FakeTransport:
    def __init__(self, responses: list[followup.HttpResponse] | None = None) -> None:
        self.responses = list(responses or [])
        self.calls: list[tuple[str, str]] = []

    def get(self, url: str, user_agent: str) -> followup.HttpResponse:
        self.calls.append((url, user_agent))
        if not self.responses:
            raise AssertionError("fake transport response queue exhausted")
        return self.responses.pop(0)


class FailingTransport(FakeTransport):
    def get(self, url: str, user_agent: str) -> followup.HttpResponse:
        self.calls.append((url, user_agent))
        raise followup.TransportError("synthetic transport failure")


class FakeClock:
    def __init__(self) -> None:
        self.elapsed = 0.0
        self.sleeps: list[float] = []

    def monotonic(self) -> float:
        return self.elapsed

    def now(self) -> datetime:
        return FIXED_TIME + timedelta(seconds=self.elapsed)

    def sleep(self, seconds: float) -> None:
        self.sleeps.append(seconds)
        self.elapsed += seconds


def json_response(payload: object, status: int = 200) -> followup.HttpResponse:
    return followup.HttpResponse(
        status,
        json.dumps(payload, separators=(",", ":")).encode("utf-8"),
        {"Content-Type": "application/json; charset=utf-8"},
    )


def product_payload(code: str, price: object = "1,49") -> dict[str, object]:
    return {
        "product": {
            "code": code,
            "name": f"Synthetic product {code}",
            "price": {"current": price, "currency": "EUR"},
        }
    }


def make_session(
    root: Path,
    transport: FakeTransport,
    *,
    max_requests: int = 10,
    robots_body: bytes = ALLOW_ALL,
) -> tuple[followup.ProbeSession, FakeClock]:
    clock = FakeClock()
    session = followup.ProbeSession(
        transport,
        followup.EvidenceWriter(root),
        max_requests,
        sleeper=clock.sleep,
        monotonic=clock.monotonic,
        clock=clock.now,
    )
    session.robots = followup.RobotsRules(followup.ROBOTS_URL, robots_body)
    return session, clock


def run_fake(
    root: Path,
    responses: list[followup.HttpResponse],
    *,
    max_requests: int = 10,
) -> tuple[dict[str, object], FakeTransport, FakeClock]:
    transport = FakeTransport(responses)
    clock = FakeClock()
    with mock.patch.dict(
        os.environ, {followup.LIVE_GATE: followup.LIVE_GATE_VALUE}, clear=True
    ), mock.patch.object(
        followup, "validate_retained_code_evidence", return_value=SYNTHETIC_EVIDENCE
    ):
        result = followup.run_live(
            root,
            max_requests,
            transport=transport,
            sleeper=clock.sleep,
            monotonic=clock.monotonic,
            clock=clock.now,
        )
    return result, transport, clock


class OfflineSocketGuard(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.create_connection_patch = mock.patch.object(
            socket,
            "create_connection",
            side_effect=AssertionError("network access attempted by offline test"),
        )
        cls.socket_connect_patch = mock.patch.object(
            socket.socket,
            "connect",
            side_effect=AssertionError("socket.connect attempted by offline test"),
        )
        cls.getaddrinfo_patch = mock.patch.object(
            socket,
            "getaddrinfo",
            side_effect=AssertionError("DNS resolution attempted by offline test"),
        )
        cls.create_connection_patch.start()
        cls.socket_connect_patch.start()
        cls.getaddrinfo_patch.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.getaddrinfo_patch.stop()
        cls.socket_connect_patch.stop()
        cls.create_connection_patch.stop()


class ReplayAndEvidenceTests(OfflineSocketGuard):
    def test_synthetic_replay_is_deterministic_minimized_and_network_free(self) -> None:
        first = followup.replay_synthetic()
        second = followup.replay_synthetic()
        self.assertEqual(first, second)
        self.assertEqual(first["network_requests"], 0)
        self.assertEqual(first["accepted_count"], 2)
        self.assertEqual(first["rejected_count"], 2)
        self.assertEqual(first["accepted_ids"], ["101004", "101007"])
        self.assertEqual(
            first["classification"], "synthetic_replay_only_not_source_evidence"
        )

    def test_offline_cli_does_not_construct_transport_or_create_output(self) -> None:
        output = io.StringIO()
        with mock.patch.object(
            followup,
            "UrllibTransport",
            side_effect=AssertionError("transport constructed in offline mode"),
        ), redirect_stdout(output):
            exit_code = followup.main(["--offline"])
        self.assertEqual(exit_code, 0)
        self.assertEqual(json.loads(output.getvalue())["network_requests"], 0)

    def test_retained_manifest_hashes_and_code_order_reproduce(self) -> None:
        evidence = followup.validate_retained_code_evidence()
        self.assertEqual(len(evidence), 2)
        self.assertTrue(
            all(tuple(item["first_five_product_codes"]) == followup.FIXED_CODES for item in evidence)
        )
        self.assertEqual(
            [item["sha256"] for item in evidence],
            [expected for _, expected in followup.RETAINED_MANIFESTS],
        )

    def test_fixed_codes_and_only_authorized_url_shape(self) -> None:
        self.assertEqual(
            followup.FIXED_CODES,
            ("101004", "101007", "101008", "101009", "101010"),
        )
        for code in followup.FIXED_CODES:
            url = followup.detail_url(code)
            self.assertEqual(followup.detail_code_from_url(url), code)
            self.assertEqual(followup.classify_path(url), "displayable_detail")
        for bad in ("101011", "abc", ""):
            with self.assertRaises(followup.ValidationError):
                followup.detail_url(bad)


class ContractAndParserTests(OfflineSocketGuard):
    def test_decimal_price_accepts_decimal_safe_locale_forms(self) -> None:
        cases = {
            "1,49": Decimal("1.49"),
            "EUR 1.234,56": Decimal("1234.56"),
            "1,234.56 EUR": Decimal("1234.56"),
            "€ 2,50": Decimal("2.50"),
            3: Decimal("3"),
            Decimal("4.20"): Decimal("4.20"),
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(followup.parse_decimal_price(value), expected)

    def test_decimal_price_rejects_missing_malformed_zero_negative_float_and_nonfinite(self) -> None:
        invalid = (
            None,
            "",
            "0",
            "0,00",
            "-1,00",
            "gratis",
            "EUR",
            True,
            False,
            1.25,
            Decimal("NaN"),
            Decimal("Infinity"),
            [],
            {},
        )
        for value in invalid:
            with self.subTest(value=value):
                with self.assertRaises(followup.ValidationError):
                    followup.parse_decimal_price(value)

    def test_structured_detail_accepts_nested_product_with_provenance_and_scope(self) -> None:
        payload = {
            "displayable": {
                "product": {
                    "productCode": "101004",
                    "displayName": "Synthetic olive oil",
                    "brand": {"name": "Synthetic brand"},
                    "format": "1 L",
                    "offers": {
                        "price": "6,99",
                        "priceCurrency": "eur",
                    },
                    "availability": "https://schema.org/InStock",
                }
            }
        }
        batch = followup.parse_structured_detail(
            payload, followup.detail_url("101004"), "101004", FIXED_TIME
        )
        self.assertEqual(len(batch.candidates), 1)
        candidate = batch.candidates[0]
        self.assertEqual(candidate.current_price, Decimal("6.99"))
        self.assertEqual(candidate.currency, "EUR")
        self.assertEqual(candidate.scope_type, "unknown_online")
        self.assertIsNone(candidate.scope_reference)
        self.assertTrue(candidate.online_available)
        self.assertTrue(
            {
                "source_url",
                "retailer_product_id",
                "name",
                "current_price",
                "currency",
                "observed_at_utc",
                "scope_type",
            }.issubset(candidate.field_provenance)
        )

    def test_path_code_is_stable_identity_when_payload_omits_id(self) -> None:
        payload = {"name": "Synthetic rice", "currentPrice": "2,10", "currency": "EUR"}
        batch = followup.parse_structured_detail(
            payload, followup.detail_url("101007"), "101007", FIXED_TIME
        )
        self.assertEqual(batch.candidates[0].retailer_product_id, "101007")
        self.assertEqual(
            batch.candidates[0].field_provenance["retailer_product_id"],
            "request.path.product_code",
        )

    def test_missing_and_invalid_fields_fail_closed_without_price_zero_or_availability(self) -> None:
        cases = (
            ({"code": "101008", "name": "Missing price", "currency": "EUR"}, "missing current price"),
            ({"code": "101008", "name": "Zero", "currentPrice": "0", "currency": "EUR"}, "finite and positive"),
            ({"code": "101008", "name": "No currency", "currentPrice": "1.00"}, "missing explicit currency"),
            ({"code": "101008", "name": "USD", "currentPrice": "1.00", "currency": "USD"}, "non-EUR"),
            ({"code": "101009", "name": "Wrong id", "currentPrice": "1.00", "currency": "EUR"}, "does not match"),
        )
        for payload, reason in cases:
            with self.subTest(reason=reason):
                batch = followup.parse_structured_detail(
                    payload, followup.detail_url("101008"), "101008", FIXED_TIME
                )
                self.assertEqual(batch.candidates, [])
                self.assertIn(reason, batch.rejections[0].reason)
                serialized = json.dumps([item.to_dict() for item in batch.rejections])
                self.assertNotIn('"current_price": 0', serialized)
                self.assertNotIn('"online_available": true', serialized)

    def test_duplicate_identity_is_rejected(self) -> None:
        item = {
            "code": "101009",
            "name": "Synthetic duplicate",
            "currentPrice": "1,20",
            "currency": "EUR",
        }
        batch = followup.parse_structured_detail(
            {"items": [item, dict(item)]},
            followup.detail_url("101009"),
            "101009",
            FIXED_TIME,
        )
        self.assertEqual(len(batch.candidates), 1)
        self.assertEqual(len(batch.rejections), 1)
        self.assertEqual(batch.rejections[0].reason, "duplicate candidate")

    def test_candidate_contract_rejects_non_decimal_non_utc_scope_identity_and_provenance(self) -> None:
        base = {
            "source": "esselunga",
            "source_url": followup.detail_url("101010"),
            "retailer_product_id": "101010",
            "name": "Synthetic",
            "current_price": Decimal("1.00"),
            "currency": "EUR",
            "observed_at_utc": FIXED_TIME,
            "scope_type": "unknown_online",
            "scope_reference": None,
            "field_provenance": {
                "source_url": "request",
                "retailer_product_id": "request",
                "name": "payload",
                "current_price": "payload",
                "currency": "payload",
                "observed_at_utc": "request",
                "scope_type": "context",
            },
        }
        followup.Candidate(**base)
        invalid = (
            {"current_price": 1.0},
            {"current_price": Decimal("0")},
            {"observed_at_utc": datetime(2026, 9, 8, 10, 0)},
            {"scope_type": "not_applicable"},
            {"currency": "USD"},
            {"retailer_product_id": "101009"},
            {"name": ""},
            {"field_provenance": {}},
            {"online_available": 1},
        )
        for changed in invalid:
            with self.subTest(changed=changed):
                with self.assertRaises(followup.ValidationError):
                    followup.Candidate(**{**base, **changed})

    def test_optional_fields_remain_null_and_availability_is_not_inferred(self) -> None:
        batch = followup.parse_structured_detail(
            product_payload("101004"), followup.detail_url("101004"), "101004", FIXED_TIME
        )
        record = batch.candidates[0].to_dict()
        self.assertIsNone(record["brand"])
        self.assertIsNone(record["online_available"])
        self.assertFalse(record["field_presence"]["online_available"])

    def test_response_classes_cover_structured_shell_empty_and_malformed(self) -> None:
        cases = (
            (json_response(product_payload("101004")), "structured_price", None),
            (json_response({}), "structured_unmapped", None),
            (followup.HttpResponse(200, b"", {"Content-Type": "application/json"}), "empty_response", "abnormal_empty_response"),
            (followup.HttpResponse(200, b"<html>shell</html>", {"Content-Type": "text/html"}), "html_shell", "abnormal_content_type"),
            (followup.HttpResponse(200, b"{bad", {"Content-Type": "application/json"}), "malformed_json", "abnormal_malformed_json"),
            (followup.HttpResponse(200, b"null", {"Content-Type": "application/json"}), "abnormal_structured_shape", "abnormal_structured_shape"),
        )
        for response, expected_class, expected_stop in cases:
            with self.subTest(expected_class=expected_class):
                _, response_class, stop_reason = followup.interpret_detail_response(
                    response, followup.detail_url("101004"), "101004", FIXED_TIME
                )
                self.assertEqual(response_class, expected_class)
                self.assertEqual(stop_reason, expected_stop)

    def test_source_result_vocabulary_is_conservative(self) -> None:
        self.assertEqual(followup.classify_source_result(10, False), "CONNECTOR_CANDIDATE")
        self.assertEqual(followup.classify_source_result(5, False), "PARTIAL_PUBLIC_ONLY")
        self.assertEqual(followup.classify_source_result(1, True), "PARTIAL_PUBLIC_ONLY")
        self.assertEqual(followup.classify_source_result(0, True), "BLOCKED_BY_CONTEXT")
        self.assertEqual(followup.classify_source_result(0, False), "NOT_FEASIBLE")


class RobotsTests(OfflineSocketGuard):
    def test_case_insensitive_exact_agent_and_longest_path_rule(self) -> None:
        rules = followup.RobotsRules(
            followup.ROBOTS_URL,
            b"""User-agent: *
Disallow: /commerce

User-agent: FOODMANAGERPERSONALRESEARCH
Disallow: /commerce
Allow: /commerce/resources/displayable/detail/code/
""",
        )
        self.assertTrue(rules.allows(followup.detail_url("101004")))
        self.assertFalse(rules.allows(f"{followup.BASE_URL}/commerce/private"))

    def test_all_proper_prefixes_deliberately_fall_back_to_wildcard_closing_a_008(self) -> None:
        product_token = followup.USER_AGENT.split("/", 1)[0]
        prefixes = ("food", "FoodManager", "foodmanagerpersonal", product_token[:-1])
        for prefix in prefixes:
            with self.subTest(prefix=prefix):
                rules = followup.RobotsRules(
                    followup.ROBOTS_URL,
                    (
                        "User-agent: *\nDisallow: /blocked\n\n"
                        f"User-agent: {prefix}\nAllow: /blocked\n"
                    ).encode("ascii"),
                )
                self.assertFalse(rules.allows(f"{followup.BASE_URL}/blocked"))
                self.assertEqual(
                    rules.summary("0" * 64)["agent_matching_policy"],
                    "case_insensitive_exact_product_token_only",
                )

    def test_generic_collision_tokens_never_suppress_wildcard(self) -> None:
        for token in ("food", "man", "search", "personal", "research"):
            with self.subTest(token=token):
                rules = followup.RobotsRules(
                    followup.ROBOTS_URL,
                    (
                        "User-agent: *\nDisallow: /blocked\n\n"
                        f"User-agent: {token}\nAllow: /\n"
                    ).encode("ascii"),
                )
                self.assertFalse(rules.allows(f"{followup.BASE_URL}/blocked"))

    def test_wildcard_fallback_allow_tie_empty_disallow_wildcard_and_end_anchor(self) -> None:
        rules = followup.RobotsRules(
            followup.ROBOTS_URL,
            b"""User-agent: *
Disallow:
Disallow: /private*
Allow: /private/public
Disallow: /exact$
Allow: /same
Disallow: /same
""",
        )
        self.assertFalse(rules.allows(f"{followup.BASE_URL}/private/item"))
        self.assertTrue(rules.allows(f"{followup.BASE_URL}/private/public/item"))
        self.assertFalse(rules.allows(f"{followup.BASE_URL}/exact"))
        self.assertTrue(rules.allows(f"{followup.BASE_URL}/exact/more"))
        self.assertTrue(rules.allows(f"{followup.BASE_URL}/same"))


class LiveSafetyTests(OfflineSocketGuard):
    def test_live_gate_requires_only_exact_one(self) -> None:
        for environment in (
            {},
            {followup.LIVE_GATE: ""},
            {followup.LIVE_GATE: "0"},
            {followup.LIVE_GATE: "true"},
            {followup.LIVE_GATE: "1 "},
            {followup.LIVE_GATE: "2"},
        ):
            with self.subTest(environment=environment):
                with self.assertRaises(followup.ProbeError):
                    followup.ensure_live_gate(environment)
        followup.ensure_live_gate({followup.LIVE_GATE: "1"})

    def test_cli_refuses_ungated_live_before_transport_evidence_read_or_output(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output_root = Path(directory) / "must-not-exist"
            stderr = io.StringIO()
            with mock.patch.dict(os.environ, {}, clear=True), mock.patch.object(
                followup,
                "UrllibTransport",
                side_effect=AssertionError("transport constructed before gate"),
            ), mock.patch.object(
                followup,
                "validate_retained_code_evidence",
                side_effect=AssertionError("evidence read before gate"),
            ), redirect_stderr(stderr):
                exit_code = followup.main(
                    ["--live", "--max-requests", "10", "--output-root", str(output_root)]
                )
            self.assertEqual(exit_code, 2)
            self.assertFalse(output_root.exists())
            self.assertIn("live mode refused", stderr.getvalue())

    def test_invalid_retained_evidence_stops_before_output_or_transport(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output_root = Path(directory) / "must-not-exist"
            transport = FakeTransport([])
            with mock.patch.dict(
                os.environ, {followup.LIVE_GATE: "1"}, clear=True
            ), mock.patch.object(
                followup,
                "validate_retained_code_evidence",
                side_effect=followup.ValidationError("synthetic retained evidence failure"),
            ):
                with self.assertRaises(followup.ValidationError):
                    followup.run_live(output_root, 10, transport=transport)
            self.assertFalse(output_root.exists())
            self.assertEqual(transport.calls, [])

    def test_cli_and_session_reject_request_eleven_and_invalid_limits(self) -> None:
        for value in ("0", "11", "-1", "abc", "1e1"):
            with self.subTest(value=value), self.assertRaises(SystemExit):
                with redirect_stderr(io.StringIO()):
                    followup.build_parser().parse_args(["--live", "--max-requests", value])
        with tempfile.TemporaryDirectory() as directory:
            for value in (0, 11, -1):
                with self.subTest(value=value), self.assertRaises(followup.ValidationError):
                    followup.ProbeSession(
                        FakeTransport([]), followup.EvidenceWriter(Path(directory)), value
                    )

    def test_request_eleven_never_reaches_transport(self) -> None:
        responses = [json_response({}) for _ in range(10)]
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport(responses)
            session, _ = make_session(Path(directory), transport)
            for index in range(10):
                code = followup.FIXED_CODES[index % len(followup.FIXED_CODES)]
                session.fetch(
                    followup.detail_url(code) + ("/" if index >= 5 else ""),
                    path_class="displayable_detail",
                    product_code=code,
                )
            with self.assertRaises(followup.StopRun):
                session.fetch(
                    followup.detail_url("101004"),
                    path_class="displayable_detail",
                    product_code="101004",
                )
            self.assertEqual(len(transport.calls), 10)
            self.assertEqual(session.stop_reason, "request_budget_exhausted")

    def test_detail_request_before_robots_stops_without_transport(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport([])
            clock = FakeClock()
            session = followup.ProbeSession(
                transport,
                followup.EvidenceWriter(Path(directory)),
                10,
                sleeper=clock.sleep,
                monotonic=clock.monotonic,
                clock=clock.now,
            )
            with self.assertRaises(followup.StopRun):
                session.fetch(
                    followup.detail_url("101004"),
                    path_class="displayable_detail",
                    product_code="101004",
                )
            self.assertEqual(transport.calls, [])
            self.assertEqual(session.stop_reason, "robots_not_loaded")

    def test_robots_disallow_stops_before_detail_transport(self) -> None:
        robots = b"User-agent: *\nDisallow: /commerce/resources/displayable/detail/\n"
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport([])
            session, _ = make_session(Path(directory), transport, robots_body=robots)
            with self.assertRaises(followup.StopRun):
                session.fetch(
                    followup.detail_url("101004"),
                    path_class="displayable_detail",
                    product_code="101004",
                )
            self.assertEqual(transport.calls, [])
            self.assertEqual(session.request_count, 0)
            self.assertEqual(session.stop_reason, "robots_disallow")

    def test_denial_statuses_stop_once_and_suppress_post_stop_retry(self) -> None:
        for status in (401, 403, 429):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as directory:
                transport = FakeTransport(
                    [followup.HttpResponse(status, b"denied", {"Content-Type": "text/plain"})]
                )
                session, _ = make_session(Path(directory), transport)
                with self.assertRaises(followup.StopRun):
                    session.fetch(
                        followup.detail_url("101004"),
                        path_class="displayable_detail",
                        product_code="101004",
                    )
                self.assertEqual(session.stop_reason, f"http_{status}")
                with self.assertRaises(followup.StopRun):
                    session.fetch(
                        followup.detail_url("101007"),
                        path_class="displayable_detail",
                        product_code="101007",
                    )
                self.assertEqual(len(transport.calls), 1)

    def test_all_challenge_markers_stop_once(self) -> None:
        markers = {
            b"CAPTCHA validation failed": "captcha_validation",
            b"verify you are human": "human_verification",
            b"cf-chl-token": "cloudflare_challenge",
            b"access denied": "access_denied_content",
            b"unusual traffic": "unusual_traffic",
        }
        for body, expected in markers.items():
            with self.subTest(expected=expected), tempfile.TemporaryDirectory() as directory:
                transport = FakeTransport(
                    [followup.HttpResponse(200, body, {"Content-Type": "text/html"})]
                )
                session, _ = make_session(Path(directory), transport)
                with self.assertRaises(followup.StopRun):
                    session.fetch(
                        followup.detail_url("101004"),
                        path_class="displayable_detail",
                        product_code="101004",
                    )
                self.assertEqual(session.stop_reason, expected)
                self.assertEqual(len(transport.calls), 1)

    def test_safe_same_code_redirect_is_sequential_and_counted(self) -> None:
        responses = [
            followup.HttpResponse(
                302,
                b"",
                {"Location": f"{followup.DETAIL_PATH_PREFIX}101004/"},
            ),
            json_response(product_payload("101004")),
        ]
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport(responses)
            session, clock = make_session(Path(directory), transport)
            response = session.fetch(
                followup.detail_url("101004"),
                path_class="displayable_detail",
                product_code="101004",
            )
            self.assertEqual(response.status, 200)
            self.assertEqual(len(transport.calls), 2)
            self.assertEqual(session.request_count, 2)
            self.assertEqual(clock.sleeps, [2.0])
            self.assertEqual(session.records[0].redirect_class, "same_host_permitted")

    def test_protected_out_of_host_query_missing_location_code_change_and_loop_redirects_stop(self) -> None:
        cases = (
            ("protected", "/login", "protected_redirect"),
            ("outside", "https://example.test/path", "redirect_outside_allowed_host"),
            ("query", f"{followup.DETAIL_PATH_PREFIX}101004?state=x", "abnormal_redirect"),
            ("missing", "", "abnormal_redirect"),
            ("code_change", f"{followup.DETAIL_PATH_PREFIX}101007", "abnormal_redirect"),
            ("loop", followup.detail_url("101004"), "abnormal_redirect"),
        )
        for label, location, expected in cases:
            with self.subTest(label=label), tempfile.TemporaryDirectory() as directory:
                transport = FakeTransport(
                    [followup.HttpResponse(302, b"", {"Location": location})]
                )
                session, _ = make_session(Path(directory), transport)
                with self.assertRaises(followup.StopRun):
                    session.fetch(
                        followup.detail_url("101004"),
                        path_class="displayable_detail",
                        product_code="101004",
                    )
                self.assertEqual(session.stop_reason, expected)
                self.assertEqual(len(transport.calls), 1)

    def test_abnormal_http_oversized_and_transport_error_stop_once(self) -> None:
        cases = (
            ("http_500", FakeTransport([followup.HttpResponse(500, b"failure")]), "abnormal_http_500"),
            ("http_204", FakeTransport([followup.HttpResponse(204, b"")]), "abnormal_http_204"),
            (
                "oversized",
                FakeTransport(
                    [followup.HttpResponse(200, b"cut", {"Content-Type": "application/json"}, truncated=True)]
                ),
                "response_too_large",
            ),
            ("transport", FailingTransport(), "transport_error"),
        )
        for label, transport, expected in cases:
            with self.subTest(label=label), tempfile.TemporaryDirectory() as directory:
                session, _ = make_session(Path(directory), transport)
                with self.assertRaises(followup.StopRun):
                    session.fetch(
                        followup.detail_url("101004"),
                        path_class="displayable_detail",
                        product_code="101004",
                    )
                self.assertEqual(session.stop_reason, expected)
                self.assertEqual(len(transport.calls), 1)

    def test_manifest_has_required_sanitized_fields_without_headers_or_sensitive_state(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport([json_response({})])
            session, _ = make_session(Path(directory), transport)
            session.fetch(
                followup.detail_url("101004"),
                path_class="displayable_detail",
                product_code="101004",
            )
            manifest = session.manifest(
                FIXED_TIME,
                FIXED_TIME,
                "fixed_codes_exhausted",
                SYNTHETIC_EVIDENCE,
                {"body_sha256": "0" * 64},
            )
            record = manifest["requests"][0]
            required = {
                "request_number",
                "observed_at_utc",
                "method",
                "sanitized_url",
                "path_class",
                "product_code",
                "request_origin",
                "status",
                "content_type",
                "byte_count",
                "redirect_class",
                "cache_replay_status",
                "payload_sha256",
                "parser_version",
                "response_class",
                "stop_reason",
            }
            self.assertTrue(required.issubset(record))
            self.assertEqual(manifest["requests_used"], 1)
            self.assertEqual(manifest["requests_authorized"], 10)
            self.assertNotIn("?", record["sanitized_url"])
            manifest_text = json.dumps(manifest).lower()
            self.assertNotIn('"headers"', manifest_text)
            self.assertNotIn("cookie", manifest_text)
            self.assertNotIn("token", manifest_text)

    def test_pacing_is_at_least_two_seconds_and_user_agent_is_fixed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport([json_response({}), json_response({})])
            session, clock = make_session(Path(directory), transport)
            for code in ("101004", "101007"):
                session.fetch(
                    followup.detail_url(code),
                    path_class="displayable_detail",
                    product_code=code,
                )
            self.assertEqual(clock.sleeps, [2.0])
            self.assertTrue(all(user_agent == followup.USER_AGENT for _, user_agent in transport.calls))

    def test_actual_output_root_must_be_exact_and_refuses_existing_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            expected = Path(directory) / "esselunga-step-00-06-01"
            outside = Path(directory) / "different-root"
            with mock.patch.object(followup, "EXPECTED_OUTPUT_ROOT", expected):
                self.assertEqual(followup.validate_live_output_root(expected), expected.resolve())
                with self.assertRaises(followup.ValidationError):
                    followup.validate_live_output_root(outside)
                expected.mkdir()
                (expected / "evidence-present").write_text("synthetic", encoding="utf-8")
                with self.assertRaises(followup.ValidationError):
                    followup.validate_live_output_root(expected)


class EndToEndFakeLiveTests(OfflineSocketGuard):
    def test_robots_is_first_and_five_codes_are_requested_once_in_order(self) -> None:
        responses = [
            followup.HttpResponse(200, ALLOW_ALL, {"Content-Type": "text/plain"}),
            *[json_response(product_payload(code)) for code in followup.FIXED_CODES],
        ]
        with tempfile.TemporaryDirectory() as directory:
            result, transport, clock = run_fake(Path(directory), responses)
            self.assertEqual(transport.calls[0][0], followup.ROBOTS_URL)
            self.assertEqual(
                [url for url, _ in transport.calls[1:]],
                [followup.detail_url(code) for code in followup.FIXED_CODES],
            )
            self.assertEqual(result["requested_codes_in_ledger_order"], list(followup.FIXED_CODES))
            self.assertEqual(result["direct_codes_attempted"], list(followup.FIXED_CODES))
            self.assertEqual(result["completed_codes"], list(followup.FIXED_CODES))
            self.assertEqual(result["requests_used"], 6)
            self.assertEqual(result["requests_authorized"], 10)
            self.assertEqual(result["source_result"], "PARTIAL_PUBLIC_ONLY")
            self.assertEqual(clock.sleeps, [2.0] * 5)

    def test_structured_unmapped_all_codes_yields_not_feasible_without_absence_overclaim(self) -> None:
        responses = [
            followup.HttpResponse(200, ALLOW_ALL, {"Content-Type": "text/plain"}),
            *[json_response({"status": "ok"}) for _ in followup.FIXED_CODES],
        ]
        with tempfile.TemporaryDirectory() as directory:
            result, _, _ = run_fake(Path(directory), responses)
            self.assertEqual(result["source_result"], "NOT_FEASIBLE")
            self.assertFalse(result["price_observed_on_sampled_surface"])
            self.assertIn("not proof", result["absence_claim"])
            self.assertEqual(result["termination_condition"], "fixed_codes_exhausted")

    def test_context_challenge_stops_immediately_and_classifies_blocked(self) -> None:
        responses = [
            followup.HttpResponse(200, ALLOW_ALL, {"Content-Type": "text/plain"}),
            followup.HttpResponse(200, b"verify you are human", {"Content-Type": "text/html"}),
            json_response(product_payload("101007")),
        ]
        with tempfile.TemporaryDirectory() as directory:
            result, transport, _ = run_fake(Path(directory), responses)
            self.assertEqual(result["source_result"], "BLOCKED_BY_CONTEXT")
            self.assertEqual(result["termination_condition"], "human_verification")
            self.assertEqual(len(transport.calls), 2)
            self.assertEqual(result["requested_codes_in_ledger_order"], ["101004"])

    def test_abnormal_content_stops_immediately_without_next_code(self) -> None:
        responses = [
            followup.HttpResponse(200, ALLOW_ALL, {"Content-Type": "text/plain"}),
            followup.HttpResponse(200, b"<html>application shell</html>", {"Content-Type": "text/html"}),
            json_response(product_payload("101007")),
        ]
        with tempfile.TemporaryDirectory() as directory:
            result, transport, _ = run_fake(Path(directory), responses)
            self.assertEqual(result["termination_condition"], "abnormal_content_type")
            self.assertEqual(result["source_result"], "NOT_FEASIBLE")
            self.assertEqual(len(transport.calls), 2)

    def test_budget_exhaustion_after_robots_prevents_detail_transport(self) -> None:
        responses = [followup.HttpResponse(200, ALLOW_ALL, {"Content-Type": "text/plain"})]
        with tempfile.TemporaryDirectory() as directory:
            result, transport, _ = run_fake(Path(directory), responses, max_requests=1)
            self.assertEqual(result["termination_condition"], "request_budget_exhausted")
            self.assertEqual(result["requests_used"], 1)
            self.assertEqual(len(transport.calls), 1)

    def test_manifest_result_and_bodies_reconcile_in_fake_run(self) -> None:
        responses = [
            followup.HttpResponse(200, ALLOW_ALL, {"Content-Type": "text/plain"}),
            *[json_response({"status": "ok"}) for _ in followup.FIXED_CODES],
        ]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            result, _, _ = run_fake(root, responses)
            manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
            stored_result = json.loads((root / "result.json").read_text(encoding="utf-8"))
            bodies = sorted((root / "responses").glob("*.body"))
            self.assertEqual(len(bodies), manifest["requests_used"])
            self.assertEqual(manifest["requests_used"], stored_result["requests_used"])
            self.assertEqual(manifest["termination_condition"], stored_result["termination_condition"])
            self.assertEqual(result["source_result"], stored_result["source_result"])
            for row, body_path in zip(manifest["requests"], bodies):
                body = body_path.read_bytes()
                self.assertEqual(row["byte_count"], len(body))
                self.assertEqual(row["payload_sha256"], followup.hashlib.sha256(body).hexdigest())


if __name__ == "__main__":
    unittest.main()
