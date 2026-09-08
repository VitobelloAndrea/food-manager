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

from experiments.esselunga import probe


ALLOW_ALL = b"User-agent: *\nAllow: /\n"
FIXED_TIME = datetime(2026, 9, 4, 10, 0, tzinfo=timezone.utc)
CAPTURED_SHELL_SHA256 = "e30bdaa3b9e12a5c357318802d904981a479814086a8243a63263854657b96d0"


class FakeTransport:
    def __init__(self, responses: list[probe.HttpResponse] | None = None) -> None:
        self.responses = list(responses or [])
        self.calls: list[tuple[str, str]] = []

    def get(self, url: str, user_agent: str) -> probe.HttpResponse:
        self.calls.append((url, user_agent))
        if self.responses:
            return self.responses.pop(0)
        return probe.HttpResponse(200, b"{}", {"Content-Type": "application/json"})


class FailingTransport(FakeTransport):
    def get(self, url: str, user_agent: str) -> probe.HttpResponse:
        self.calls.append((url, user_agent))
        raise probe.TransportError("synthetic transport failure")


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


def make_session(
    root: Path,
    transport: FakeTransport,
    max_requests: int = 25,
    robots_body: bytes = ALLOW_ALL,
) -> tuple[probe.ProbeSession, FakeClock]:
    clock = FakeClock()
    session = probe.ProbeSession(
        transport,
        probe.EvidenceWriter(root),
        max_requests,
        sleeper=clock.sleep,
        monotonic=clock.monotonic,
        clock=clock.now,
    )
    session.robots[probe.ONLINE_HOST] = probe.RobotsRules(probe.ROBOTS_URL, robots_body)
    return session, clock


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
            side_effect=AssertionError("socket.getaddrinfo attempted by offline test"),
        )
        cls.create_connection_patch.start()
        cls.socket_connect_patch.start()
        cls.getaddrinfo_patch.start()

    @classmethod
    def tearDownClass(cls) -> None:
        cls.getaddrinfo_patch.stop()
        cls.socket_connect_patch.stop()
        cls.create_connection_patch.stop()


class ReplayTests(OfflineSocketGuard):
    def test_synthetic_replay_is_deterministic_paginated_and_minimized(self) -> None:
        first = probe.replay_fixture()
        second = probe.replay_fixture()
        self.assertEqual(first, second)
        self.assertEqual(first["network_requests"], 0)
        self.assertEqual(first["page_count"], 2)
        self.assertEqual(first["pagination_links_followed"], 1)
        self.assertEqual(first["accepted_count"], 4)
        self.assertEqual(first["rejected_count"], 6)
        self.assertLess(probe.fixture_path().stat().st_size, 10_000)
        reasons = {item["reason"] for item in first["rejections"]}
        self.assertIn("duplicate candidate", reasons)
        self.assertIn("price must be finite and positive", reasons)
        self.assertIn("missing stable retailer product identifier", reasons)

    def test_real_captured_shell_prioritizes_application_bundle_within_static_cap(self) -> None:
        for cycle_root in (
            "esselunga-step-00-01-01",
            "esselunga-step-00-01-02",
        ):
            with self.subTest(cycle_root=cycle_root):
                shell_path = (
                    probe.repository_local_root()
                    / cycle_root
                    / "responses"
                    / "05-landing.body"
                )
                self.assertTrue(shell_path.is_file(), "required captured shell is missing")
                body = shell_path.read_bytes()
                self.assertEqual(
                    probe.hashlib.sha256(body).hexdigest(), CAPTURED_SHELL_SHA256
                )
                targets = probe.discover_targets(
                    body,
                    "https://spesaonline.esselunga.it/commerce/nav/supermercato",
                    "text/html",
                )
                static_urls = [url for url, kind in targets if kind == "static_asset"]
                bundle = "https://spesaonline.esselunga.it/ng-app/shell.min.js"
                self.assertEqual(static_urls[0], bundle)
                self.assertIn(bundle, static_urls[: probe.STATIC_ASSET_REQUEST_CAP])
        self.assertGreater(probe.STATIC_ASSET_REQUEST_CAP, 2)

    def test_offline_cli_never_builds_live_transport(self) -> None:
        output = io.StringIO()
        with mock.patch.object(
            probe,
            "UrllibTransport",
            side_effect=AssertionError("transport constructed in offline mode"),
        ), redirect_stdout(output):
            exit_code = probe.main(["--offline"])
        self.assertEqual(exit_code, 0)
        result = json.loads(output.getvalue())
        self.assertEqual(result["network_requests"], 0)
        self.assertEqual(result["classification"], "synthetic_replay_only_not_source_evidence")

    def test_fixture_covers_promotion_unavailable_missing_malformed_and_schema_drift(self) -> None:
        fixture = json.loads(probe.fixture_path().read_text(encoding="utf-8"))
        products = [item for page in fixture["pages"] for item in page["products"]]
        self.assertTrue(any(item.get("promotion") for item in products))
        self.assertTrue(any(item.get("availableOnline") is False for item in products))
        self.assertTrue(any("price" not in item for item in products))
        self.assertTrue(any(item.get("price", {}).get("current") == "gratis" for item in products))
        self.assertTrue(any(item.get("schemaChanged") for item in products))


class ContractAndParserTests(OfflineSocketGuard):
    def test_decimal_price_accepts_italian_and_decimal_safe_forms(self) -> None:
        cases = {
            "1,49": Decimal("1.49"),
            "EUR 1.234,56": Decimal("1234.56"),
            "1,234.56 EUR": Decimal("1234.56"),
            "2.50": Decimal("2.50"),
            3: Decimal("3"),
            Decimal("4.20"): Decimal("4.20"),
        }
        for value, expected in cases.items():
            with self.subTest(value=value):
                self.assertEqual(probe.parse_decimal_price(value), expected)

    def test_decimal_price_rejects_missing_zero_negative_malformed_float_and_nonfinite(self) -> None:
        for value in (None, "", "0", "-1,00", "gratis", 1.2, Decimal("NaN")):
            with self.subTest(value=value):
                with self.assertRaises(probe.ValidationError):
                    probe.parse_decimal_price(value)

    def test_candidate_requires_utc_scope_eur_identity_name_and_provenance(self) -> None:
        base = {
            "source": "esselunga",
            "source_url": "https://spesaonline.esselunga.it/_synthetic/product/1",
            "retailer_product_id": "1",
            "observed_at_utc": FIXED_TIME,
            "scope_type": "unknown_online",
            "scope_reference": None,
            "current_price": Decimal("1.00"),
            "currency": "EUR",
            "name": "Synthetic",
            "field_provenance": {
                "source_url": "fixture",
                "retailer_product_id": "fixture",
                "name": "fixture",
                "current_price": "fixture",
                "currency": "fixture",
                "scope_type": "context",
                "observed_at_utc": "context",
            },
        }
        probe.Candidate(**base)
        invalid_variants = [
            {"scope_type": "not_applicable"},
            {"currency": "USD"},
            {"name": ""},
            {"retailer_product_id": ""},
            {"observed_at_utc": datetime(2026, 9, 4, 10, 0)},
            {"field_provenance": {}},
        ]
        for changed in invalid_variants:
            values = {**base, **changed}
            with self.subTest(changed=changed):
                with self.assertRaises(probe.ValidationError):
                    probe.Candidate(**values)

    def test_parser_keeps_missing_optional_fields_null_and_does_not_infer_availability(self) -> None:
        payload = {
            "products": [
                {
                    "id": "x1",
                    "url": "https://spesaonline.esselunga.it/_synthetic/product/x1",
                    "name": "Minimal",
                    "price": {"current": "1,00", "currency": "EUR"},
                }
            ]
        }
        batch = probe.parse_json_payload(
            payload,
            "https://spesaonline.esselunga.it/_synthetic/catalog",
            FIXED_TIME,
            "unknown_online",
            None,
        )
        self.assertEqual(len(batch.candidates), 1)
        record = batch.candidates[0].to_dict()
        self.assertIsNone(record["brand"])
        self.assertIsNone(record["online_available"])
        self.assertFalse(record["field_presence"]["online_available"])
        self.assertIn("current_price", record["field_provenance"])

    def test_json_ld_product_is_parsed_with_explicit_availability(self) -> None:
        document = b"""<html><script type="application/ld+json">{
          "@type":"Product", "sku":"sku-9", "name":"Synthetic milk",
          "url":"https://spesaonline.esselunga.it/_synthetic/product/sku-9",
          "offers":{"price":"1,75","priceCurrency":"EUR","availability":"https://schema.org/OutOfStock"}
        }</script></html>"""
        batch, _ = probe.parse_html_payload(
            document,
            "https://spesaonline.esselunga.it/_synthetic/product/sku-9",
            FIXED_TIME,
            "unknown_online",
            None,
        )
        self.assertEqual(len(batch.candidates), 1)
        self.assertFalse(batch.candidates[0].online_available)

    def test_candidate_limit_is_twenty(self) -> None:
        products = [
            {
                "id": str(index),
                "name": f"Product {index}",
                "price": {"current": "1,00", "currency": "EUR"},
            }
            for index in range(30)
        ]
        batch = probe.parse_json_payload(
            {"products": products},
            "https://spesaonline.esselunga.it/_synthetic/catalog",
            FIXED_TIME,
            "unknown_online",
            None,
        )
        self.assertEqual(len(batch.candidates), 20)

    def test_source_result_definitions_are_conservative(self) -> None:
        self.assertEqual(probe.classify_source_result(10, True, False), "CONNECTOR_CANDIDATE")
        self.assertEqual(probe.classify_source_result(10, False, False), "PARTIAL_PUBLIC_ONLY")
        self.assertEqual(probe.classify_source_result(1, False, True), "PARTIAL_PUBLIC_ONLY")
        self.assertEqual(probe.classify_source_result(0, False, True), "BLOCKED_BY_CONTEXT")
        self.assertEqual(probe.classify_source_result(0, False, False), "NOT_FEASIBLE")


class LiveSafetyTests(OfflineSocketGuard):
    def test_live_gate_requires_exact_value(self) -> None:
        for environment in ({}, {probe.LIVE_GATE: "true"}, {probe.LIVE_GATE: "0"}):
            with self.subTest(environment=environment):
                with self.assertRaises(probe.ProbeError):
                    probe.ensure_live_gate(environment)
        probe.ensure_live_gate({probe.LIVE_GATE: "1"})

    def test_cli_refuses_ungated_live_before_transport_or_output(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output_root = Path(directory) / "must-not-exist"
            stderr = io.StringIO()
            with mock.patch.dict(os.environ, {}, clear=True), mock.patch.object(
                probe,
                "UrllibTransport",
                side_effect=AssertionError("transport constructed before gate"),
            ), redirect_stderr(stderr):
                exit_code = probe.main(
                    ["--live", "--max-requests", "25", "--output-root", str(output_root)]
                )
            self.assertEqual(exit_code, 2)
            self.assertFalse(output_root.exists())
            self.assertIn("live mode refused", stderr.getvalue())

    def test_cli_and_session_reject_request_ceiling_above_twenty_five(self) -> None:
        with self.assertRaises(SystemExit):
            with redirect_stderr(io.StringIO()):
                probe.build_parser().parse_args(["--live", "--max-requests", "26"])
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(probe.ValidationError):
                probe.ProbeSession(FakeTransport(), probe.EvidenceWriter(Path(directory)), 26)

    def test_request_twenty_six_is_impossible_with_fake_transport(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport()
            session, _ = make_session(Path(directory), transport, max_requests=25)
            for index in range(25):
                session.fetch(f"https://spesaonline.esselunga.it/_synthetic/safe/{index}")
            with self.assertRaises(probe.StopRun):
                session.fetch("https://spesaonline.esselunga.it/_synthetic/safe/25")
            self.assertEqual(len(transport.calls), 25)
            self.assertEqual(session.request_count, 25)
            self.assertEqual(session.stop_reason, "request_budget_exhausted")

    def test_robots_disallow_stops_before_transport(self) -> None:
        rules = b"User-agent: *\nDisallow: /private\nAllow: /\n"
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport()
            session, _ = make_session(Path(directory), transport, robots_body=rules)
            with self.assertRaises(probe.StopRun):
                session.fetch("https://spesaonline.esselunga.it/private/catalog")
            self.assertEqual(transport.calls, [])
            self.assertEqual(session.request_count, 0)
            self.assertEqual(session.stop_reason, "robots_disallow")
            self.assertFalse(session.policy_decisions[-1]["allowed"])

    def test_robots_uses_specific_group_prefix_longest_match_case_and_allow_tie(self) -> None:
        prefix_rules = probe.RobotsRules(
            probe.ROBOTS_URL,
            b"""User-agent: *
Disallow: /priority

User-agent: FOODMANAGER
Disallow: /priority

User-agent: foodmanagerpersonal
Allow: /priority
""",
        )
        self.assertTrue(prefix_rules.allows("https://spesaonline.esselunga.it/priority"))

        exact_rules = probe.RobotsRules(
            probe.ROBOTS_URL,
            b"""User-agent: *
Disallow: /catalog
Allow: /catalog/public

User-agent: FoodManagerPersonalResearch
Disallow: /private
Allow: /private/public
Disallow: /same
Allow: /same
""",
        )
        self.assertTrue(exact_rules.allows("https://spesaonline.esselunga.it/catalog"))
        self.assertFalse(exact_rules.allows("https://spesaonline.esselunga.it/private/item"))
        self.assertTrue(exact_rules.allows("https://spesaonline.esselunga.it/private/public/item"))
        self.assertTrue(exact_rules.allows("https://spesaonline.esselunga.it/same"))

    def test_robots_ignores_substring_colliding_unrelated_groups(self) -> None:
        for unrelated in ("food", "man", "search", "personal", "research"):
            with self.subTest(unrelated=unrelated):
                rules = probe.RobotsRules(
                    probe.ROBOTS_URL,
                    (
                        "User-agent: *\nDisallow: /blocked\n\n"
                        f"User-agent: {unrelated}\nAllow: /\n"
                    ).encode("ascii"),
                )
                self.assertFalse(
                    rules.allows("https://spesaonline.esselunga.it/blocked/product")
                )

    def test_robots_falls_back_to_wildcard_when_no_specific_group_matches(self) -> None:
        rules = probe.RobotsRules(
            probe.ROBOTS_URL,
            b"""User-agent: *
Disallow: /blocked

User-agent: CompletelyDifferentBot
Allow: /
""",
        )
        self.assertFalse(rules.allows("https://spesaonline.esselunga.it/blocked"))

    def test_actual_live_output_must_be_gitignored_local_child(self) -> None:
        outside = probe.repository_local_root().parent / "tracked-evidence"
        with mock.patch.dict(os.environ, {probe.LIVE_GATE: "1"}, clear=True):
            with self.assertRaises(probe.ValidationError):
                probe.run_live(outside, 1)

    def test_denial_statuses_stop_without_retry(self) -> None:
        for status in (401, 403, 429):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as directory:
                transport = FakeTransport(
                    [probe.HttpResponse(status, b"denied", {"Content-Type": "text/plain"})]
                )
                session, _ = make_session(Path(directory), transport)
                with self.assertRaises(probe.StopRun):
                    session.fetch("https://spesaonline.esselunga.it/_synthetic/catalog")
                self.assertEqual(len(transport.calls), 1)
                self.assertEqual(session.stop_reason, f"http_{status}")
                with self.assertRaises(probe.StopRun):
                    session.fetch("https://spesaonline.esselunga.it/_synthetic/other")
                self.assertEqual(len(transport.calls), 1)

    def test_captcha_content_stops_without_retry(self) -> None:
        response = probe.HttpResponse(
            200,
            b"<html><title>CAPTCHA validation failed</title></html>",
            {"Content-Type": "text/html"},
        )
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport([response])
            session, _ = make_session(Path(directory), transport)
            with self.assertRaises(probe.StopRun):
                session.fetch("https://spesaonline.esselunga.it/_synthetic/catalog")
            self.assertEqual(len(transport.calls), 1)
            self.assertEqual(session.stop_reason, "captcha_validation")

    def test_protected_redirect_stops_without_following(self) -> None:
        response = probe.HttpResponse(
            302,
            b"",
            {"Content-Type": "text/html", "Location": "/checkout"},
        )
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport([response])
            session, _ = make_session(Path(directory), transport)
            with self.assertRaises(probe.StopRun):
                session.fetch("https://spesaonline.esselunga.it/_synthetic/catalog")
            self.assertEqual(len(transport.calls), 1)
            self.assertEqual(session.stop_reason, "protected_redirect")
            self.assertEqual(session.records[0].redirect_class, "protected")

    def test_safe_redirect_is_followed_sequentially_and_counted(self) -> None:
        responses = [
            probe.HttpResponse(
                302,
                b"",
                {"Content-Type": "text/html", "Location": "/public-target"},
            ),
            probe.HttpResponse(200, b"ok", {"Content-Type": "text/plain"}),
        ]
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport(responses)
            session, clock = make_session(Path(directory), transport)
            final = session.fetch("https://spesaonline.esselunga.it/_synthetic/start")
            self.assertEqual(final.status, 200)
            self.assertEqual(len(transport.calls), 2)
            self.assertEqual(session.request_count, 2)
            self.assertEqual(clock.sleeps, [2.0])
            self.assertTrue(all(call[1] == probe.USER_AGENT for call in transport.calls))

    def test_redirect_hop_context_indicator_is_recorded_in_manifest(self) -> None:
        responses = [
            probe.HttpResponse(
                302,
                b"",
                {"Location": "/commerce/nav/onboarding"},
            ),
            probe.HttpResponse(200, b"ok", {"Content-Type": "text/plain"}),
        ]
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport(responses)
            session, _ = make_session(Path(directory), transport)
            session.fetch("https://spesaonline.esselunga.it/_synthetic/start")
            manifest = session.manifest(
                FIXED_TIME,
                FIXED_TIME,
                "discovery_queue_exhausted",
                {
                    "static_asset_requests": probe.STATIC_ASSET_REQUEST_CAP,
                    "page_requests": probe.PAGE_REQUEST_CAP,
                    "accepted_candidates": probe.CANDIDATE_LIMIT,
                },
                {},
            )
            self.assertIn("onboarding_route", manifest["context_indicators"])
            self.assertIn("onboarding_route", manifest["requests"][1]["context_indicators"])

    def test_query_values_are_never_emitted_so_query_robots_rules_are_vacuous(self) -> None:
        robots = b"User-agent: *\nDisallow: *state=*\nDisallow: *freevisit=*\n"
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport()
            session, _ = make_session(Path(directory), transport, robots_body=robots)
            session.fetch(
                "https://spesaonline.esselunga.it/_synthetic/catalog?state=secret&freevisit=1"
            )
            self.assertEqual(
                transport.calls[0][0],
                "https://spesaonline.esselunga.it/_synthetic/catalog",
            )
            self.assertNotIn("?", session.policy_decisions[0]["sanitized_url"])

    def test_abnormal_redirect_body_and_transport_failures_stop_once(self) -> None:
        cases = [
            (
                "missing_location",
                FakeTransport([probe.HttpResponse(302, b"", {})]),
                "abnormal_redirect",
            ),
            (
                "outside_host",
                FakeTransport(
                    [probe.HttpResponse(302, b"", {"Location": "https://example.test/"})]
                ),
                "redirect_outside_allowed_hosts",
            ),
            (
                "oversized",
                FakeTransport(
                    [
                        probe.HttpResponse(
                            200,
                            b"truncated",
                            {"Content-Type": "text/plain"},
                            truncated=True,
                        )
                    ]
                ),
                "response_too_large",
            ),
            (
                "abnormal_status",
                FakeTransport(
                    [probe.HttpResponse(500, b"failure", {"Content-Type": "text/plain"})]
                ),
                "abnormal_http_500",
            ),
            ("transport", FailingTransport(), "transport_error"),
        ]
        for label, transport, expected in cases:
            with self.subTest(label=label), tempfile.TemporaryDirectory() as directory:
                session, _ = make_session(Path(directory), transport)
                with self.assertRaises(probe.StopRun):
                    session.fetch("https://spesaonline.esselunga.it/_synthetic/catalog")
                self.assertEqual(session.stop_reason, expected)
                self.assertEqual(len(transport.calls), 1)
                with self.assertRaises(probe.StopRun):
                    session.fetch("https://spesaonline.esselunga.it/_synthetic/retry")
                self.assertEqual(len(transport.calls), 1)

    def test_manifest_is_sanitized_complete_and_has_no_headers_or_query(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            transport = FakeTransport(
                [probe.HttpResponse(200, b"payload", {"Content-Type": "application/json"})]
            )
            session, _ = make_session(Path(directory), transport)
            session.fetch("https://spesaonline.esselunga.it/_synthetic/catalog?page=2")
            manifest = session.manifest(
                FIXED_TIME,
                FIXED_TIME,
                "discovery_queue_exhausted",
                {
                    "static_asset_requests": probe.STATIC_ASSET_REQUEST_CAP,
                    "page_requests": probe.PAGE_REQUEST_CAP,
                    "accepted_candidates": probe.CANDIDATE_LIMIT,
                },
                {
                    "static_asset_requests": 0,
                    "page_requests": 1,
                    "accepted_candidates": 0,
                },
            )
            record = manifest["requests"][0]
            self.assertEqual(manifest["request_count"], 1)
            self.assertEqual(manifest["requests_used"], 1)
            self.assertEqual(manifest["requests_authorized"], 25)
            self.assertEqual(manifest["termination_condition"], "discovery_queue_exhausted")
            self.assertEqual(
                manifest["discovery_caps"]["static_asset_requests"],
                probe.STATIC_ASSET_REQUEST_CAP,
            )
            self.assertEqual(manifest["concurrency"], 1)
            self.assertEqual(manifest["minimum_interval_seconds"], 2.0)
            self.assertNotIn("?", record["sanitized_url"])
            self.assertNotIn("headers", json.dumps(manifest).lower())
            self.assertEqual(record["payload_sha256"], probe.hashlib.sha256(b"payload").hexdigest())
            required = {
                "request_number",
                "observed_at_utc",
                "method",
                "sanitized_url",
                "path_class",
                "status",
                "content_type",
                "byte_count",
                "redirect_class",
                "cache_status",
                "payload_sha256",
                "parser_version",
                "stop_reason",
                "context_indicators",
            }
            self.assertTrue(required.issubset(record))

    def test_fake_live_requests_application_bundle_before_vendor_libraries(self) -> None:
        shell = b"""<html>
<script src='/ng-app/libs/jquery.min.js'></script>
<script src='/ng-app/libs/angular-1.8.2.min.js'></script>
<script src='/ng-app/shell.min.js?rev=synthetic'></script>
</html>"""
        responses = [
            probe.HttpResponse(200, ALLOW_ALL, {"Content-Type": "text/plain"}),
            probe.HttpResponse(200, shell, {"Content-Type": "text/html"}),
            probe.HttpResponse(200, b"var app = {};", {"Content-Type": "application/javascript"}),
        ]
        with tempfile.TemporaryDirectory() as directory, mock.patch.dict(
            os.environ, {probe.LIVE_GATE: "1"}, clear=True
        ):
            transport = FakeTransport(responses)
            result = probe.run_live(Path(directory), 3, transport=transport)
            self.assertEqual(
                transport.calls[2][0],
                "https://spesaonline.esselunga.it/ng-app/shell.min.js",
            )
            self.assertEqual(result["requests_used"], 3)
            self.assertEqual(result["requests_authorized"], 3)
            self.assertEqual(result["termination_condition"], "request_budget_exhausted")

    def test_end_to_end_fake_live_fetches_robots_first_and_classifies_context(self) -> None:
        responses = [
            probe.HttpResponse(200, ALLOW_ALL, {"Content-Type": "text/plain"}),
            probe.HttpResponse(
                200,
                b"<html>Inserisci il tuo indirizzo per visualizzare i prezzi</html>",
                {"Content-Type": "text/html"},
            ),
            probe.HttpResponse(200, b"<html>FAQ</html>", {"Content-Type": "text/html"}),
        ]
        with tempfile.TemporaryDirectory() as directory, mock.patch.dict(
            os.environ, {probe.LIVE_GATE: "1"}, clear=True
        ), mock.patch.object(probe.time, "sleep", return_value=None):
            transport = FakeTransport(responses)
            result = probe.run_live(Path(directory), 3, transport=transport)
            self.assertEqual(transport.calls[0][0], probe.ROBOTS_URL)
            self.assertEqual(result["request_count"], 3)
            self.assertEqual(result["source_result"], "BLOCKED_BY_CONTEXT")
            self.assertTrue((Path(directory) / "manifest.json").exists())
            manifest = json.loads((Path(directory) / "manifest.json").read_text(encoding="utf-8"))
            self.assertEqual(manifest["requests"][0]["path_class"], "robots")
            self.assertEqual(manifest["requests_used"], 3)
            self.assertEqual(manifest["requests_authorized"], 3)
            self.assertEqual(manifest["termination_condition"], "request_budget_exhausted")


if __name__ == "__main__":
    unittest.main()
