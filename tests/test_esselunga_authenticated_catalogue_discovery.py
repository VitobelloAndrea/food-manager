from __future__ import annotations

import contextlib
import io
import json
import os
import socket
import subprocess
import tempfile
import unittest
from datetime import UTC, datetime
from decimal import Decimal
from pathlib import Path
from unittest import mock

from experiments.esselunga import authenticated_catalogue_discovery as discovery


def robots_allow() -> discovery.RobotsRules:
    return discovery.RobotsRules(
        b"User-agent: FoodManager\nAllow: /commerce/\nDisallow: /commerce/nav/authentication\n"
    )


def candidate(identity: str = "SKU-1") -> discovery.Candidate:
    return discovery.Candidate(
        retailer_listing_id=identity,
        name="Synthetic item",
        current_price=Decimal("1.25"),
        currency="EUR",
        observed_at="2026-09-09T12:00:00.000000Z",
        retailer="Esselunga",
        scope="authenticated_online",
        context_alias="operator_selected_context",
        source_path_class="catalogue_listing",
        provenance={
            "identity": "$.productId",
            "name": "$.name",
            "current_price": "$.currentPrice",
            "currency": "$.price_literal",
        },
    )


class NoExternalEffectsTestCase(unittest.TestCase):
    def setUp(self) -> None:
        local_app_data = Path(os.environ.get("LOCALAPPDATA", "C:/missing-local-app-data"))
        blocked_paths = {
            os.path.normcase(os.path.abspath(path))
            for path in (
                Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
                Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
                Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
                Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
                local_app_data / "FoodManager" / "esselunga-step-00-07-01-browser-profile",
            )
        }
        original_open = io.open
        original_stat = os.stat
        original_lstat = os.lstat
        original_scandir = os.scandir

        def blocked(path: object) -> bool:
            return os.path.normcase(os.path.abspath(os.fspath(path))) in blocked_paths

        def guarded_open(path, *args, **kwargs):
            if blocked(path):
                raise AssertionError("real browser/profile access forbidden")
            return original_open(path, *args, **kwargs)

        def guarded_stat(path, *args, **kwargs):
            if blocked(path):
                raise AssertionError("real browser/profile access forbidden")
            return original_stat(path, *args, **kwargs)

        def guarded_lstat(path, *args, **kwargs):
            if blocked(path):
                raise AssertionError("real browser/profile access forbidden")
            return original_lstat(path, *args, **kwargs)

        def guarded_scandir(path):
            if blocked(path):
                raise AssertionError("real browser/profile access forbidden")
            return original_scandir(path)

        self.guards = [
            mock.patch.object(socket, "create_connection", side_effect=AssertionError("network forbidden")),
            mock.patch.object(socket, "getaddrinfo", side_effect=AssertionError("dns forbidden")),
            mock.patch.object(socket.socket, "connect", side_effect=AssertionError("socket forbidden")),
            mock.patch.object(subprocess, "Popen", side_effect=AssertionError("process forbidden")),
            mock.patch.object(
                discovery.PlaywrightBrowserAdapter,
                "_playwright",
                side_effect=AssertionError("browser launch forbidden"),
            ),
            mock.patch.object(io, "open", side_effect=guarded_open),
            mock.patch.object(os, "stat", side_effect=guarded_stat),
            mock.patch.object(os, "lstat", side_effect=guarded_lstat),
            mock.patch.object(os, "scandir", side_effect=guarded_scandir),
        ]
        for guard in self.guards:
            guard.start()

    def tearDown(self) -> None:
        for guard in reversed(self.guards):
            guard.stop()


class OfflineReplayTests(NoExternalEffectsTestCase):
    def test_offline_replay_is_deterministic_and_has_no_external_effect(self) -> None:
        first = discovery.offline_replay()
        second = discovery.offline_replay()
        first.pop("parser_version")
        second.pop("parser_version")
        self.assertEqual(first, second)
        self.assertEqual(first["network_requests"], 0)
        self.assertEqual(first["browser_launches"], 0)
        self.assertEqual(first["requests_used"], 3)
        self.assertEqual(first["candidates_used"], 20)
        self.assertEqual(first["source_result"], "AUTHENTICATED_BATCH_CANDIDATE")

    def test_offline_cli_does_not_touch_default_evidence_or_browser(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            before = set(Path(temporary).rglob("*"))
            output = io.StringIO()
            with contextlib.redirect_stdout(output), mock.patch.object(Path, "cwd", return_value=Path(temporary)):
                self.assertEqual(discovery.main(["--offline"]), 0)
            after = set(Path(temporary).rglob("*"))
        self.assertEqual(before, after)
        value = json.loads(output.getvalue())
        self.assertEqual(value["network_requests"], 0)

    def test_modes_are_mutually_exclusive(self) -> None:
        parser = discovery.build_parser()
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            parser.parse_args(["--offline", "--discover"])
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):
            parser.parse_args([])


class PathAndGateTests(NoExternalEffectsTestCase):
    def make_paths(self, root: Path) -> discovery.RuntimePaths:
        repository = root / "repo"
        local_app_data = root / "local-app-data"
        (repository / ".local").mkdir(parents=True)
        local_app_data.mkdir()
        return discovery.RuntimePaths(
            repository=repository,
            evidence=repository / ".local" / "esselunga-step-00-07-01",
            tooling=repository / ".local" / "esselunga-step-00-07-01-tooling",
            profile=local_app_data / "FoodManager" / "esselunga-step-00-07-01-browser-profile",
            local_app_data=local_app_data,
        )

    def test_live_gate_requires_exact_value(self) -> None:
        for value in (None, "", "0", "true", " 1", "1 "):
            environment = {} if value is None else {discovery.LIVE_GATE_NAME: value}
            with self.assertRaisesRegex(discovery.ValidationError, "live_gate_refused"):
                discovery.ensure_live_gate(environment)
        discovery.ensure_live_gate({discovery.LIVE_GATE_NAME: "1"})

    def test_ungated_cli_refuses_before_paths_dependency_or_adapter(self) -> None:
        touched = []
        with (
            mock.patch.dict(os.environ, {}, clear=True),
            mock.patch.object(discovery.RuntimePaths, "default", side_effect=lambda _: touched.append("paths")),
            mock.patch.object(discovery, "playwright_version", side_effect=lambda: touched.append("dependency")),
            contextlib.redirect_stderr(io.StringIO()),
        ):
            self.assertEqual(discovery.main(["--prepare-profile"]), 2)
        self.assertEqual(touched, [])

    def test_exact_runtime_paths_pass_for_injected_adapter(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            paths = self.make_paths(Path(temporary))
            validated = discovery.validate_runtime_paths(paths)
        self.assertEqual(validated.evidence.name, "esselunga-step-00-07-01")

    def test_evidence_tooling_and_profile_escape_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            paths = self.make_paths(Path(temporary))
            bad_values = (
                discovery.RuntimePaths(paths.repository, paths.repository / "evidence", paths.tooling, paths.profile, paths.local_app_data),
                discovery.RuntimePaths(paths.repository, paths.evidence, paths.repository / "tools", paths.profile, paths.local_app_data),
                discovery.RuntimePaths(paths.repository, paths.evidence, paths.tooling, paths.repository / "profile", paths.local_app_data),
            )
            for bad in bad_values:
                with self.subTest(bad=bad), self.assertRaises(discovery.ValidationError):
                    discovery.validate_runtime_paths(bad)

    def test_reparse_component_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            paths = self.make_paths(Path(temporary))
            with mock.patch.object(discovery, "_is_reparse", side_effect=lambda path: Path(path).name == ".local"):
                with self.assertRaisesRegex(discovery.ValidationError, "path_reparse_point"):
                    discovery.validate_runtime_paths(paths)

    def test_prepare_refuses_preexisting_profile_evidence_and_marker(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            paths = self.make_paths(Path(temporary))
            paths.profile.mkdir(parents=True)
            with self.assertRaisesRegex(discovery.ValidationError, "profile_preexists"):
                discovery.validate_phase_ownership(paths, "prepare")
            paths.profile.rmdir()
            paths.profile.parent.rmdir()
            paths.evidence.mkdir()
            (paths.evidence / "unknown.json").write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(discovery.ValidationError, "evidence_preexists"):
                discovery.validate_phase_ownership(paths, "prepare")

    def test_discover_requires_successful_prepare_and_profile(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            paths = self.make_paths(Path(temporary))
            paths.evidence.mkdir()
            with self.assertRaisesRegex(discovery.ValidationError, "prepare_evidence_missing"):
                discovery.validate_phase_ownership(paths, "discover")
            discovery.atomic_json(paths.evidence / "prepare-invocation.json", {"phase": "prepare"})
            discovery.atomic_json(paths.evidence / "prepare-manifest.json", {"phase_result": "STOPPED"})
            with self.assertRaisesRegex(discovery.ValidationError, "preparation_not_successful"):
                discovery.validate_phase_ownership(paths, "discover")
            discovery.atomic_json(paths.evidence / "prepare-manifest.json", {"phase_result": "PREPARED"})
            with self.assertRaisesRegex(discovery.ValidationError, "dedicated_profile_missing"):
                discovery.validate_phase_ownership(paths, "discover")

    def test_injected_adapter_cannot_bypass_path_guard(self) -> None:
        class Fake:
            called = False

            def run(self, config, ledger, paths):
                self.called = True

        with tempfile.TemporaryDirectory() as temporary:
            paths = self.make_paths(Path(temporary))
            paths = discovery.RuntimePaths(
                paths.repository,
                paths.repository / "wrong",
                paths.tooling,
                paths.profile,
                paths.local_app_data,
            )
            adapter = Fake()
            with self.assertRaises(discovery.ValidationError):
                discovery.execute_phase(
                    discovery.PhaseConfig("prepare", 200),
                    paths,
                    adapter,
                    browser_version="152.0.4191.66",
                    dependency_version="1.62.0",
                )
        self.assertFalse(adapter.called)


class RobotsTests(NoExternalEffectsTestCase):
    def test_proper_prefix_agent_beats_more_permissive_wildcard(self) -> None:
        rules = discovery.RobotsRules(
            b"User-agent: FoodManager\nDisallow: /commerce/catalogue/private\n\n"
            b"User-agent: *\nAllow: /\n"
        )
        self.assertFalse(rules.allowed("https://spesaonline.esselunga.it/commerce/catalogue/private"))
        self.assertTrue(rules.allowed("https://spesaonline.esselunga.it/commerce/catalogue/public"))

    def test_longest_matching_agent_groups_combine(self) -> None:
        rules = discovery.RobotsRules(
            b"User-agent: foodmanager\nDisallow: /a\n\n"
            b"User-agent: FOODMANAGER\nAllow: /a/open\n\n"
            b"User-agent: food\nAllow: /\n"
        )
        self.assertFalse(rules.allowed("https://spesaonline.esselunga.it/a/closed"))
        self.assertTrue(rules.allowed("https://spesaonline.esselunga.it/a/open"))

    def test_wildcard_fallback_longest_path_and_allow_tie(self) -> None:
        rules = discovery.RobotsRules(
            b"User-agent: *\nDisallow: /catalogue/*\nAllow: /catalogue/open$\n"
        )
        self.assertTrue(rules.allowed("https://spesaonline.esselunga.it/catalogue/open"))
        self.assertFalse(rules.allowed("https://spesaonline.esselunga.it/catalogue/open/more"))

    def test_empty_disallow_allows_and_query_is_evaluated(self) -> None:
        rules = discovery.RobotsRules(b"User-agent: *\nDisallow:\nDisallow: /*state=*\n")
        self.assertTrue(rules.allowed("https://spesaonline.esselunga.it/commerce/"))
        self.assertFalse(rules.allowed("https://spesaonline.esselunga.it/commerce/?state=value"))

    def test_robots_reject_oversized_and_non_utf8(self) -> None:
        with self.assertRaisesRegex(discovery.ValidationError, "robots_oversized"):
            discovery.RobotsRules(b"x" * (discovery.MAX_ROBOTS_BYTES + 1))
        with self.assertRaisesRegex(discovery.ValidationError, "robots_not_utf8"):
            discovery.RobotsRules(b"\xff")


class RequestPolicyTests(NoExternalEffectsTestCase):
    def new_ledger(self, phase: str = "discover", maximum: int = 250, prior: int = 0) -> discovery.RunLedger:
        ledger = discovery.RunLedger(phase, maximum, combined_prior_requests=prior)
        body = b"User-agent: *\nAllow: /\n"
        ledger.authorize_request(1, discovery.ROBOTS_URL, "GET", "document", is_top_level=True)
        ledger.record_response(1, 200, body=body, content_class="text")
        ledger.finish_request(1)
        return ledger

    def test_robots_must_be_first(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        with self.assertRaisesRegex(discovery.StopRun, "robots_not_first"):
            ledger.authorize_request(1, discovery.CATALOGUE_URL, "GET", "document", is_top_level=True)
        self.assertEqual(ledger.requests_used, 0)
        self.assertEqual(len(ledger.blocked_attempts), 1)

    def test_attempted_request_201_is_blocked_before_dispatch(self) -> None:
        ledger = self.new_ledger("prepare", 200)
        rules = robots_allow()
        for ordinal in range(2, 201):
            ledger.authorize_request(ordinal, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, operator_control=True, robots=rules)
            ledger.finish_request(ordinal)
        self.assertEqual(ledger.requests_used, 200)
        with self.assertRaisesRegex(discovery.StopRun, "request_budget_exhausted"):
            ledger.authorize_request(201, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, operator_control=True, robots=rules)
        self.assertEqual(ledger.requests_used, 200)
        self.assertEqual(ledger.blocked_attempts[-1]["reason"], "phase_request_budget")

    def test_attempted_request_251_is_blocked_before_dispatch(self) -> None:
        ledger = self.new_ledger("discover", 250)
        rules = robots_allow()
        for ordinal in range(2, 251):
            ledger.authorize_request(ordinal, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, robots=rules)
            ledger.finish_request(ordinal)
        with self.assertRaisesRegex(discovery.StopRun, "request_budget_exhausted"):
            ledger.authorize_request(251, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, robots=rules)
        self.assertEqual(ledger.requests_used, 250)

    def test_combined_attempt_451_is_blocked_before_dispatch(self) -> None:
        ledger = self.new_ledger("discover", 300, prior=200)
        rules = robots_allow()
        for ordinal in range(2, 251):
            ledger.authorize_request(ordinal, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, robots=rules)
            ledger.finish_request(ordinal)
        self.assertEqual(ledger.combined_requests_used, 450)
        with self.assertRaisesRegex(discovery.StopRun, "combined_request_budget_exhausted"):
            ledger.authorize_request(251, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, robots=rules)
        self.assertEqual(ledger.requests_used, 250)
        self.assertEqual(ledger.blocked_attempts[-1]["reason"], "combined_request_budget")

    def test_concurrency_measures_passive_overlap(self) -> None:
        ledger = self.new_ledger()
        rules = robots_allow()
        for key in (2, 3, 4):
            ledger.authorize_request(key, discovery.CATALOGUE_URL, "GET", "script", is_top_level=False, robots=rules)
        self.assertEqual(ledger.peak_concurrency, 3)
        ledger.finish_request(2)
        ledger.finish_request(3)
        ledger.finish_request(4)
        self.assertEqual(ledger.active_requests, 0)

    def test_401_403_429_are_immediate_protection_stops(self) -> None:
        for status in (401, 403, 429):
            with self.subTest(status=status):
                ledger = self.new_ledger()
                rules = robots_allow()
                ledger.authorize_request(2, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, robots=rules)
                with self.assertRaisesRegex(discovery.StopRun, f"http_{status}"):
                    ledger.record_response(2, status)
                self.assertEqual(discovery.classify_source_result(ledger), "BLOCKED_BY_PROTECTION")

    def test_challenge_stops_and_post_stop_is_suppressed(self) -> None:
        ledger = self.new_ledger()
        rules = robots_allow()
        ledger.authorize_request(2, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, robots=rules)
        with self.assertRaisesRegex(discovery.StopRun, "challenge_or_access_denial"):
            ledger.record_response(2, 200, body=b"Please verify you are human", content_class="html")
        used = ledger.requests_used
        with self.assertRaises(discovery.StopRun):
            ledger.authorize_request(3, discovery.CATALOGUE_URL, "GET", "xhr", is_top_level=False, robots=rules)
        self.assertEqual(ledger.requests_used, used)
        self.assertEqual(ledger.blocked_attempts[-1]["reason"], "post_stop_suppressed")

    def test_robots_disallow_stops_before_dispatch(self) -> None:
        ledger = self.new_ledger()
        rules = discovery.RobotsRules(b"User-agent: FoodManager\nDisallow: /commerce/nav/supermercato\n")
        with self.assertRaisesRegex(discovery.StopRun, "robots_disallow"):
            ledger.authorize_request(2, discovery.CATALOGUE_URL, "GET", "document", is_top_level=True, robots=rules)
        self.assertEqual(ledger.requests_used, 1)

    def test_foreign_top_level_protected_path_and_sensitive_query_stop(self) -> None:
        cases = (
            ("https://example.test/catalogue", "unexpected_top_level_host"),
            ("https://spesaonline.esselunga.it/commerce/nav/account", "protected_or_abnormal_redirect"),
            ("https://spesaonline.esselunga.it/commerce/?token=value", "protected_or_abnormal_redirect"),
        )
        for url, reason in cases:
            with self.subTest(url=url):
                ledger = self.new_ledger()
                with self.assertRaisesRegex(discovery.StopRun, reason):
                    ledger.authorize_request(2, url, "GET", "document", is_top_level=True, robots=robots_allow())
                self.assertEqual(ledger.requests_used, 1)

    def test_third_party_subresource_and_media_are_pre_dispatch_blocks(self) -> None:
        ledger = self.new_ledger()
        with self.assertRaises(discovery.ValidationError):
            ledger.authorize_request(2, "https://analytics.example.test/pixel", "GET", "script", is_top_level=False, robots=robots_allow())
        self.assertIsNone(ledger.stop_reason)
        with self.assertRaises(discovery.ValidationError):
            ledger.authorize_request(3, "https://www.esselunga.it/media/image", "GET", "image", is_top_level=False, robots=robots_allow())
        self.assertEqual(ledger.requests_used, 1)

    def test_post_only_allowed_for_manual_auth_or_active_read_only_action(self) -> None:
        manual = self.new_ledger("prepare", 200)
        manual.authorize_request(
            2,
            "https://spesaonline.esselunga.it/commerce/authentication/login",
            "POST",
            "xhr",
            is_top_level=False,
            operator_control=True,
            robots=robots_allow(),
        )
        automated = self.new_ledger()
        automated.authorize_request(
            2,
            "https://spesaonline.esselunga.it/commerce/catalogue/category",
            "POST",
            "xhr",
            is_top_level=False,
            active_action="pagination",
            robots=robots_allow(),
        )
        blocked = self.new_ledger()
        with self.assertRaisesRegex(discovery.StopRun, "unexpected_state_changing_behavior"):
            blocked.authorize_request(
                2,
                "https://spesaonline.esselunga.it/commerce/catalogue/category",
                "POST",
                "xhr",
                is_top_level=False,
                robots=robots_allow(),
            )

    def test_abnormal_error_rate_stops(self) -> None:
        ledger = self.new_ledger("discover", 250)
        rules = robots_allow()
        for key in range(2, 20):
            ledger.authorize_request(key, discovery.CATALOGUE_URL, "GET", "script", is_top_level=False, robots=rules)
            ledger.record_response(key, 500 if key <= 6 else 200)
            ledger.finish_request(key)
        ledger.authorize_request(20, discovery.CATALOGUE_URL, "GET", "script", is_top_level=False, robots=rules)
        with self.assertRaisesRegex(discovery.StopRun, "abnormal_response_rate"):
            ledger.record_response(20, 200)


class BudgetAndPaginationTests(NoExternalEffectsTestCase):
    def test_sixth_action_fourth_page_and_twenty_first_candidate_stop(self) -> None:
        action_ledger = discovery.RunLedger("discover", 250)
        for index in range(5):
            action_ledger.add_action("catalogue_navigation", index * 5.0)
        with self.assertRaisesRegex(discovery.StopRun, "action_budget_exhausted"):
            action_ledger.add_action("pagination", 25.0)

        page_ledger = discovery.RunLedger("discover", 250)
        for index in range(3):
            page_ledger.add_page("synthetic", {f"SKU-{index}"})
        with self.assertRaisesRegex(discovery.StopRun, "page_budget_exhausted"):
            page_ledger.add_page("synthetic", {"SKU-4"})

        candidate_ledger = discovery.RunLedger("discover", 250)
        for index in range(20):
            candidate_ledger.add_candidate(candidate(f"SKU-{index}"))
        with self.assertRaisesRegex(discovery.StopRun, "candidate_budget_exhausted"):
            candidate_ledger.add_candidate(candidate("SKU-20"))
        self.assertEqual(len(candidate_ledger.candidates), 20)

    def test_action_pacing_is_at_least_five_seconds(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        ledger.add_action("catalogue_navigation", 10.0)
        with self.assertRaisesRegex(discovery.StopRun, "action_pacing_violation"):
            ledger.add_action("pagination", 14.999)
        safe = discovery.RunLedger("discover", 250)
        safe.add_action("catalogue_navigation", 10.0)
        safe.add_action("pagination", 15.0)
        self.assertEqual(safe.actions[1]["seconds_since_prior_action"], 5.0)

    def test_lower_configured_caps_are_structural(self) -> None:
        ledger = discovery.RunLedger(
            "discover", 10, authorized_actions=1, authorized_pages=1, authorized_candidates=1
        )
        ledger.add_action("catalogue_navigation", 0.0)
        with self.assertRaisesRegex(discovery.StopRun, "action_budget_exhausted"):
            ledger.add_action("pagination", 5.0)

    def test_duplicate_identity_is_rejected_without_consuming_cap(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        self.assertTrue(ledger.add_candidate(candidate("SKU-1")))
        self.assertFalse(ledger.add_candidate(candidate("SKU-1")))
        self.assertEqual(len(ledger.candidates), 1)
        self.assertEqual(ledger.candidate_rejections["duplicate_identity"], 1)

    def test_second_page_advancement_requires_nonempty_disjoint_sets(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        ledger.add_page("one", {"A", "B"})
        ledger.add_page("two", {"C", "D"})
        self.assertTrue(ledger.pagination_evidence()["advanced_without_duplication"])
        duplicate = discovery.RunLedger("discover", 250)
        duplicate.add_page("one", {"A", "B"})
        duplicate.add_page("two", {"B", "C"})
        self.assertFalse(duplicate.pagination_evidence()["advanced_without_duplication"])

    def test_estimate_is_unknown_without_explicit_inputs(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        ledger.add_page("one", {"A"})
        self.assertEqual(discovery.weekly_request_estimate(ledger)["value"], "unknown")

    def test_estimate_formula_is_reproducible(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        ledger.requests.extend(
            [
                discovery.RequestRecord(1, "2026-01-01T00:00:00Z", {"path_class": "landing"}),
                discovery.RequestRecord(2, "2026-01-01T00:00:01Z", {"path_class": "static_asset"}),
                discovery.RequestRecord(3, "2026-01-01T00:00:02Z", {"path_class": "catalogue_listing"}),
                discovery.RequestRecord(4, "2026-01-01T00:00:03Z", {"path_class": "catalogue_listing"}),
            ]
        )
        ledger.add_page("one", {"A"})
        ledger.add_page("two", {"B"})
        ledger.batch_observations.append(
            discovery.BatchObservation(record_count=10, page_size=10, total_count=25, page_number=0, continuation_explicit=True)
        )
        estimate = discovery.weekly_request_estimate(ledger)
        self.assertEqual(estimate["value"], 5)  # 2 shell + ceil(25/10) * 1


class CandidateAndParserTests(NoExternalEffectsTestCase):
    def test_decimal_parser_is_locale_safe_and_fail_closed(self) -> None:
        self.assertEqual(discovery.parse_decimal_price("1,25 €"), Decimal("1.25"))
        self.assertEqual(discovery.parse_decimal_price("1.234,56 EUR"), Decimal("1234.56"))
        for invalid in (None, True, 1.2, "", "free", "0", "-1", "NaN"):
            with self.subTest(invalid=invalid), self.assertRaises(discovery.ValidationError):
                discovery.parse_decimal_price(invalid)

    def test_structured_candidate_requires_explicit_eur(self) -> None:
        mapping = {"productId": "SKU-1", "name": "Item", "currentPrice": "2,50", "currency": "EUR"}
        parsed = discovery.candidate_from_mapping(mapping, "$.items[0]", datetime(2026, 9, 9, tzinfo=UTC), "catalogue_listing")
        self.assertEqual(parsed.current_price, Decimal("2.50"))
        self.assertEqual(parsed.scope, "authenticated_online")
        without_currency = dict(mapping)
        without_currency.pop("currency")
        with self.assertRaisesRegex(discovery.ValidationError, "required_field_missing"):
            discovery.candidate_from_mapping(without_currency, "$", datetime.now(UTC), "catalogue_listing")

    def test_explicit_optional_fields_are_preserved_but_not_inferred(self) -> None:
        mapping = {
            "productId": "SKU-2",
            "name": "Item",
            "currentPrice": "3,00 €",
            "unitPrice": "6,00 €/kg",
            "promotionText": "Synthetic promotion",
            "onlineAvailability": False,
        }
        parsed = discovery.candidate_from_mapping(mapping, "$", datetime.now(UTC), "catalogue_listing")
        self.assertEqual(parsed.unit_price, "6,00 €/kg")
        self.assertEqual(parsed.promotion_text, "Synthetic promotion")
        self.assertFalse(parsed.online_availability)
        self.assertIsNone(parsed.brand)

    def test_candidate_contract_rejects_identity_currency_scope_time_and_provenance(self) -> None:
        base = candidate().evidence()
        base["current_price"] = Decimal(base["current_price"])
        cases = {
            "identity": {"retailer_listing_id": "unsafe identity"},
            "currency": {"currency": "USD"},
            "scope": {"scope": "generic_online"},
            "context": {"context_alias": "20100"},
            "time": {"observed_at": "2026-09-09T12:00:00"},
            "provenance": {"provenance": {}},
        }
        for name, replacement in cases.items():
            value = {**base, **replacement}
            with self.subTest(name=name), self.assertRaises((discovery.ValidationError, ValueError)):
                discovery.Candidate(**value)

    def test_parser_accepts_batch_records_and_observes_counts(self) -> None:
        payload = {
            "items": [
                {"productCode": "A", "name": "Alpha", "price": {"amount": "1,20", "currency": "EUR"}},
                {"productCode": "B", "name": "Beta", "currentPrice": "2,30 €"},
            ],
            "pageSize": 20,
            "totalCount": 40,
            "pageNumber": 1,
            "hasNext": True,
        }
        body = json.dumps(payload).encode()
        candidates, rejections, batch = discovery.parse_catalogue_payload(body, datetime.now(UTC), "catalogue_listing")
        self.assertEqual([item.retailer_listing_id for item in candidates], ["A", "B"])
        self.assertEqual(rejections, [])
        self.assertEqual(batch.record_count, 2)
        self.assertEqual(batch.page_size, 20)
        self.assertEqual(batch.total_count, 40)
        self.assertTrue(batch.continuation_explicit)

    def test_malformed_oversized_schema_drift_and_duplicate_payload_fail_closed(self) -> None:
        with self.assertRaisesRegex(discovery.ValidationError, "catalogue_payload_malformed"):
            discovery.parse_catalogue_payload(b"{bad", datetime.now(UTC), "catalogue")
        with self.assertRaisesRegex(discovery.StopRun, "catalogue_payload_oversized"):
            discovery.parse_catalogue_payload(b" " * (discovery.MAX_CATALOGUE_BODY_BYTES + 1), datetime.now(UTC), "catalogue")
        schema = json.dumps({"items": [{"productId": "A", "name": "No price"}]}).encode()
        parsed, rejections, _ = discovery.parse_catalogue_payload(schema, datetime.now(UTC), "catalogue")
        self.assertEqual(parsed, [])
        self.assertEqual(rejections, ["schema_rejected"])
        duplicate = json.dumps(
            {"items": [{"productId": "A", "name": "One", "currentPrice": "1 €"}, {"productId": "A", "name": "Two", "currentPrice": "2 €"}]}
        ).encode()
        parsed, rejections, _ = discovery.parse_catalogue_payload(duplicate, datetime.now(UTC), "catalogue")
        self.assertEqual(len(parsed), 1)
        self.assertIn("duplicate_identity", rejections)

    def test_rendered_candidate_needs_stable_identity_name_and_explicit_eur(self) -> None:
        parsed = discovery.parse_rendered_card("SKU-1", "Item", "Item 2,49 €", datetime.now(UTC))
        self.assertEqual(parsed.current_price, Decimal("2.49"))
        for values in ((None, "Item", "2 €"), ("A", None, "2 €"), ("A", "Item", "2.00")):
            with self.assertRaises(discovery.ValidationError):
                discovery.parse_rendered_card(*values, datetime.now(UTC))

    def test_candidate_and_url_evidence_reject_or_remove_malicious_personal_shapes(self) -> None:
        for unsafe_name in (
            "Person user@example.test",
            "See https://example.test/private",
            r"C:\Users\person\profile",
            "Bearer abcdefghijklmnop",
        ):
            with self.subTest(unsafe_name=unsafe_name), self.assertRaises(discovery.ValidationError):
                discovery.Candidate(
                    **{
                        **candidate().evidence(),
                        "current_price": Decimal("1.25"),
                        "name": unsafe_name,
                    }
                )
        descriptor = discovery.sanitized_request_descriptor(
            "https://spesaonline.esselunga.it/commerce/catalogue?email=user%40example.test&token=private#secret",
            "GET",
            "xhr",
        )
        encoded = json.dumps(descriptor)
        self.assertNotIn("user", encoded)
        self.assertNotIn("private", encoded)
        self.assertNotIn("secret", encoded)
        self.assertEqual(descriptor["path_class"], "sensitive_query")


class ClassificationAndEvidenceTests(NoExternalEffectsTestCase):
    def batch_ledger(self) -> discovery.RunLedger:
        ledger = discovery.RunLedger("discover", 250)
        ledger.session_reused = True
        for index in range(10):
            ledger.add_candidate(candidate(f"SKU-{index}"))
        ledger.add_page("one", {f"SKU-{index}" for index in range(5)})
        ledger.add_page("two", {f"SKU-{index}" for index in range(5, 10)})
        ledger.batch_observations.append(
            discovery.BatchObservation(record_count=10, page_size=10, total_count=100, page_number=0, continuation_explicit=True)
        )
        ledger.requests.append(discovery.RequestRecord(1, "2026-01-01T00:00:00Z", {"path_class": "catalogue_listing"}))
        return ledger

    def test_exact_source_result_vocabulary_and_conservative_routing(self) -> None:
        self.assertEqual(len(discovery.SOURCE_RESULTS), 5)
        self.assertEqual(discovery.classify_source_result(self.batch_ledger()), "AUTHENTICATED_BATCH_CANDIDATE")
        partial = discovery.RunLedger("discover", 250)
        partial.session_reused = True
        partial.add_candidate(candidate())
        self.assertEqual(discovery.classify_source_result(partial), "AUTHENTICATED_PARTIAL")
        reauth = discovery.RunLedger("discover", 250)
        reauth.session_reused = False
        reauth.stop_reason = "login_required_during_discovery"
        self.assertEqual(discovery.classify_source_result(reauth), "REAUTH_REQUIRED")
        protected = discovery.RunLedger("discover", 250)
        protected.stop_reason = "http_429"
        self.assertEqual(discovery.classify_source_result(protected), "BLOCKED_BY_PROTECTION")
        empty = discovery.RunLedger("discover", 250)
        empty.session_reused = True
        empty.phase_result = "DISCOVERY_COMPLETED"
        self.assertEqual(discovery.classify_source_result(empty), "NOT_FEASIBLE")
        failed = discovery.RunLedger("discover", 250)
        failed.session_reused = True
        failed.stop_reason = "transport_or_browser_failure"
        self.assertEqual(discovery.classify_source_result(failed), "BLOCKED_BY_PROTECTION")

    def test_manifest_is_minimized_and_reconciles_counts(self) -> None:
        ledger = self.batch_ledger()
        ledger.robots_first = True
        ledger.robots_bytes = 42
        ledger.robots_sha256 = "A" * 64
        manifest = discovery.phase_manifest(
            discovery.PhaseConfig("discover", 250), ledger, "152.0.4191.66", "1.62.0"
        )
        encoded = json.dumps(manifest).lower()
        self.assertEqual(manifest["budgets"]["candidates_used"], 10)
        self.assertEqual(manifest["source_result"], "AUTHENTICATED_BATCH_CANDIDATE")
        self.assertNotIn("raw_authenticated_body", encoded.replace('"raw_authenticated_bodies": 0', ""))
        for forbidden in ("authorization", "set-cookie", "request_headers", "response_headers", "post_data", "storage_state"):
            self.assertNotIn(forbidden, encoded)
        self.assertEqual(manifest["retention"]["session_or_account_values"], 0)
        self.assertEqual(manifest["direct_monetary_cost_eur"], "0.00")

    def test_sanitized_descriptor_retains_only_query_names_and_classes(self) -> None:
        value = discovery.sanitized_request_descriptor(
            "https://spesaonline.esselunga.it/commerce/catalogue/category?page=secret-value&sort=other#fragment",
            "GET",
            "xhr",
        )
        encoded = json.dumps(value)
        self.assertEqual(value["query_names"], ["page", "sort"])
        self.assertNotIn("secret-value", encoded)
        self.assertNotIn("fragment", encoded)
        self.assertNotIn("/commerce/", encoded)

    def test_user_agent_uses_installed_major_and_fixed_suffix(self) -> None:
        value = discovery.browser_user_agent("152.0.4191.66")
        self.assertIn("Edg/152.0.0.0", value)
        self.assertTrue(value.endswith(discovery.USER_AGENT_SUFFIX))
        with self.assertRaises(discovery.ValidationError):
            discovery.browser_user_agent("unknown")

    def test_phase_limits_reject_values_above_frozen_caps(self) -> None:
        invalid = (
            discovery.PhaseConfig("prepare", 201),
            discovery.PhaseConfig("discover", 251),
            discovery.PhaseConfig("discover", 250, max_actions=6),
            discovery.PhaseConfig("discover", 250, max_pages=4),
            discovery.PhaseConfig("discover", 250, max_candidates=21),
        )
        for config in invalid:
            with self.subTest(config=config), self.assertRaises(discovery.ValidationError):
                config.validate()

    def test_dependency_version_must_be_exact(self) -> None:
        with mock.patch("importlib.metadata.version", return_value="1.61.0"):
            with self.assertRaisesRegex(discovery.DependencyUnavailable, "playwright_version_not_exact"):
                discovery.playwright_version()

    def test_failed_dispatched_request_is_terminal_transport_stop(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        ledger.authorize_request(1, discovery.ROBOTS_URL, "GET", "document", is_top_level=True)
        ledger.finish_request(1, failed=True)
        self.assertEqual(ledger.stop_reason, "transport_or_browser_failure")
        self.assertEqual(discovery.classify_source_result(ledger), "BLOCKED_BY_PROTECTION")

    def test_forbidden_browser_export_and_capture_apis_are_absent(self) -> None:
        source = Path(discovery.__file__).read_text(encoding="utf-8")
        forbidden_snippets = (
            ".cookies(",
            ".storage_state(",
            "record_har_",
            "record_video_",
            ".screenshot(",
            ".tracing.",
            "request.post_data",
            "request.headers",
            "response.headers",
            "context.request",
            "page.evaluate(",
            "fetch(",
        )
        for snippet in forbidden_snippets:
            with self.subTest(snippet=snippet):
                self.assertNotIn(snippet, source)


class FakeLifecycleTests(NoExternalEffectsTestCase):
    def make_paths(self, root: Path) -> discovery.RuntimePaths:
        repository = root / "repo"
        local_app_data = root / "local-app-data"
        (repository / ".local").mkdir(parents=True)
        local_app_data.mkdir()
        return discovery.RuntimePaths(
            repository=repository,
            evidence=repository / ".local" / "esselunga-step-00-07-01",
            tooling=repository / ".local" / "esselunga-step-00-07-01-tooling",
            profile=local_app_data / "FoodManager" / "esselunga-step-00-07-01-browser-profile",
            local_app_data=local_app_data,
        )

    def test_prepare_and_discover_are_each_one_use_and_counts_reconcile(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            paths = self.make_paths(Path(temporary))
            prepare_ledger, prepare_manifest = discovery.execute_phase(
                discovery.PhaseConfig("prepare", 200),
                paths,
                discovery.SyntheticBrowserAdapter("ordinary"),
                browser_version="152.0.4191.66",
                dependency_version="1.62.0",
            )
            self.assertEqual(prepare_ledger.requests_used, 2)
            self.assertEqual(prepare_manifest["phase_result"], "PREPARED")
            self.assertTrue((paths.evidence / "prepare-invocation.json").is_file())
            with self.assertRaisesRegex(discovery.ValidationError, "prepare_already_invoked"):
                discovery.execute_phase(
                    discovery.PhaseConfig("prepare", 200),
                    paths,
                    discovery.SyntheticBrowserAdapter(),
                    browser_version="152.0.4191.66",
                    dependency_version="1.62.0",
                )
            paths.profile.mkdir(parents=True)
            discover_ledger, discover_manifest = discovery.execute_phase(
                discovery.PhaseConfig("discover", 250),
                paths,
                discovery.SyntheticBrowserAdapter("ordinary"),
                browser_version="152.0.4191.66",
                dependency_version="1.62.0",
            )
            self.assertEqual(discover_ledger.requests_used, 3)
            self.assertEqual(discover_manifest["budgets"]["combined_prior_requests"], 2)
            self.assertEqual(discover_manifest["budgets"]["combined_requests_used"], 5)
            self.assertEqual(discover_manifest["source_result"], "AUTHENTICATED_BATCH_CANDIDATE")
            with self.assertRaisesRegex(discovery.ValidationError, "discover_already_invoked"):
                discovery.execute_phase(
                    discovery.PhaseConfig("discover", 250),
                    paths,
                    discovery.SyntheticBrowserAdapter(),
                    browser_version="152.0.4191.66",
                    dependency_version="1.62.0",
                )

    def test_expired_session_is_not_repaired(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        discovery.SyntheticBrowserAdapter("reauth").run(
            discovery.PhaseConfig("discover", 250),
            ledger,
            discovery.RuntimePaths(Path("."), Path("."), Path("."), Path("."), Path(".")),
        )
        self.assertFalse(ledger.session_reused)
        self.assertEqual(ledger.stop_reason, "login_required_during_discovery")
        self.assertEqual(ledger.requests_used, 1)
        self.assertEqual(discovery.classify_source_result(ledger), "REAUTH_REQUIRED")

    def test_synthetic_protection_stop_has_no_retry(self) -> None:
        ledger = discovery.RunLedger("discover", 250)
        discovery.SyntheticBrowserAdapter("robots_disallow").run(
            discovery.PhaseConfig("discover", 250),
            ledger,
            discovery.RuntimePaths(Path("."), Path("."), Path("."), Path("."), Path(".")),
        )
        self.assertEqual(ledger.stop_reason, "robots_disallow")
        self.assertEqual(ledger.requests_used, 1)
        self.assertEqual(discovery.classify_source_result(ledger), "BLOCKED_BY_PROTECTION")

    def test_operator_wait_exits_on_preexisting_stop_without_page_access(self) -> None:
        class ForbiddenPage:
            def is_closed(self):
                raise AssertionError("page must not be inspected after stop")

        ledger = discovery.RunLedger("prepare", 200)
        ledger.stop_reason = "unexpected_state_changing_behavior"
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaisesRegex(
            discovery.StopRun, "unexpected_state_changing_behavior"
        ):
            discovery.PlaywrightBrowserAdapter._wait_for_operator(
                ForbiddenPage(), ledger, lambda: None
            )


if __name__ == "__main__":
    unittest.main()
