---
artifact: fix_implementation_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "fix-01"
status: "READY"
created_on: "2026-09-07"
original_implementation_prompt: "docs/prompt/00-01-01-esselunga-online-data-spike.md"
failed_audit_report: "docs/audit/00-01-01-esselunga-online-data-spike-audit-report.md"
implementation_summary: "docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md"
audit_prompt: "docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit.md"
---

# Fix prompt — Step 0.1: Esselunga public online-data feasibility spike, cycle fix-01

## Mission

Correct the three major findings in [the failed audit report](../audit/00-01-01-esselunga-online-data-spike-audit-report.md) without expanding the original task.

The original spike was safe, well tested, and honest about its request record. It failed because its discovery method deterministically discarded the only first-party Esselunga application bundle — the asset class the original prompt authorized "to identify response contracts" — and then misdescribed why. The `NOT_FEASIBLE` conclusion on a **mandatory** retailer was therefore never pushed to the edge of its own authorized request budget.

This cycle re-runs the same bounded experiment with corrected discovery, corrected robots matching, and corrected disclosure. It does not widen access, and it does not presume the result will change: `NOT_FEASIBLE` remains a fully valid outcome.

## Required reading

Read completely before making changes:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. `docs/prompt/00-01-01-esselunga-online-data-spike.md` — the original frozen prompt; every requirement in it remains binding
6. `docs/summary/00-01-01-esselunga-online-data-spike.md`
7. `docs/research/00-01-esselunga-online-data-spike.md`
8. `docs/audit/00-01-01-esselunga-online-data-spike-audit-report.md`
9. this fix prompt
10. `docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit.md`
11. `experiments/esselunga/probe.py`, `experiments/esselunga/README.md`, `tests/test_esselunga_spike.py`
12. `GROCERY_DATA_FEASIBILITY.md`, especially §105–109 (Esselunga findings), §221, §658, the scraping rules, location semantics, and legal limitations

## Preconditions

- `IMPLEMENTATION_STATUS.md` says Step 0.1 cycle `00-01-01` is `FIX_REQUIRED` and cycle `00-01-02` is `READY`.
- The original prompt, audit prompt, summary, research report, and audit report remain unchanged. Confirm the two original prompt hashes still reproduce: implementation `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7`, audit `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D`.
- Record SHA-256 of this fix prompt and its paired fix audit prompt before substantive work. The pair is frozen from that point.
- Inspect the whole worktree and preserve unrelated user changes.
- Set Step 0.1 cycle `00-01-02` to `IN_PROGRESS` before substantive work.
- Do not edit or delete `.local/esselunga-step-00-01-01/`. It is the prior cycle's evidence and must remain intact for comparison.

## Blocking findings

| Finding ID | Required correction | Required regression evidence |
|---|---|---|
| A-001 | Fix static-asset discovery so a first-party application bundle is preferred over generic third-party vendor libraries. `discover_targets()` currently sorts by `(priority, url)`, which is alphabetical within a priority band and put `/ng-app/shell.min.js` last of seven; `run_live()` then took only the first two under `static_count >= 2`. Replace the ordering with an explicit relevance rule (for example: de-prioritise well-known vendor library names such as `angular`, `jquery`, `hammer`, `slick`, `swiper`, `remodal`, and prefer assets not under a `libs/`-style path), and raise the static-asset cap to a documented value that the 25-request budget can absorb. Then perform **one** new manually gated live invocation so the application bundle is actually retrieved and searched for a public catalog/price contract. | Offline tests asserting the corrected ordering and cap against the real captured shell body, proving the first-party bundle is selected within the cap; a new live manifest showing the bundle was requested; a report section stating what the bundle did or did not reveal |
| A-002 | Correct the causal disclosure. State that the bundle was excluded **inside** the single authorized invocation by the probe's own selection order and internal caps, with 10 of 25 authorized requests unused — not because the invocation had ended. Disclose every internal discovery cap (`static_count`, `page_count`, the 20-candidate limit) and the actual termination condition of each run, in both the research report and the fix summary. | Corrected report and summary text; a mandatory "requests used versus authorized" and "termination condition" field in the method section and in the machine-readable manifest |
| A-003 | Fix `RobotsRules.allows()` user-agent group selection. The current `agent in product_token` substring test lets any unrelated robots group named `food`, `man`, `search`, `personal`, or `research` be treated as ours and suppress the `*` group entirely. Replace it with the standard rule: a group applies when its agent token, compared case-insensitively, equals the product token or is a proper prefix of it; the longest matching agent token wins; fall back to `*` when none matches. | A regression test using a hostile robots file in which a `*` group disallows a path and an unrelated `research`/`food` group allows everything, asserting the path stays **disallowed**; existing robots tests must still pass |

Additionally correct these non-blocking findings, which are cheap and in the same code paths:

| Finding ID | Required correction | Required regression evidence |
|---|---|---|
| A-004 | Robots rules keyed on query strings (`*state=*`, `*freevisit=*` in the live file) can never match because `sanitize_url()` strips the query first. Either evaluate robots against the pre-sanitisation URL, or document the invariant explicitly in `README.md` and the report and assert it in a test. | A test proving the chosen behaviour |
| A-005 | `context_indicators()` is never evaluated on intermediate redirect URLs, so the `/commerce/nav/onboarding` hop produced no `onboarding_route` indicator and `result.json` recorded `context_indicators: []`. Evaluate indicators on every recorded request URL, including redirect hops, and record them in the manifest. | A test asserting an indicator is captured from a redirect hop; the new run's indicator list |

`A-006` and `A-007` are `NOTE` severity and require no code change. Do not assume sitemap identifier uniqueness in any new claim.

## Preserved original requirements

Every requirement and acceptance criterion of the original frozen prompt remains binding and must be re-evidenced in this cycle: **R1–R9** and **AC1–AC8**, exactly as worded in [00-01-01-esselunga-online-data-spike.md](00-01-01-esselunga-online-data-spike.md). In particular the following, which the audit confirmed as passing, must not regress:

- the `FOOD_MANAGER_RUN_LIVE_ESSELUNGA=1` gate refusing before transport and output creation;
- the hard 25-request ceiling and the impossibility of request 26;
- robots fetched first, sequential requests, concurrency one, minimum two-second interval;
- no-retry stops on 401/403/429, CAPTCHA/challenge content, protected/out-of-host/missing-location redirects, oversized bodies, transport errors, robots disallow, and budget exhaustion;
- decimal-safe positive EUR price validation rejecting missing, zero, negative, malformed, float, and non-finite values;
- required identity, UTC time, explicit online scope, and field provenance on every accepted candidate;
- a deterministic, network-free default test suite and replay path;
- sanitized manifest URLs with no headers, cookies, tokens, query values, or address data;
- raw payloads confined to gitignored `.local/`;
- exactly one source-result value from the fixed vocabulary, chosen conservatively.

The source-result classification must be re-derived from this cycle's evidence. `NOT_FEASIBLE` remains a fully valid outcome and must not be avoided by widening access.

## Authorized scope and non-goals

Authorized paths:

```text
experiments/esselunga/probe.py
experiments/esselunga/README.md
experiments/esselunga/fixtures/
tests/test_esselunga_spike.py
docs/research/00-01-esselunga-online-data-spike.md      # corrected, with a dated fix-cycle section
docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md
IMPLEMENTATION_STATUS.md                                 # current snapshot only
```

Not authorized:

- any change to the original prompt, original audit prompt, original summary, or the audit report;
- deletion or modification of `.local/esselunga-step-00-01-01/`;
- opportunistic refactors, restructuring, or renaming beyond the three corrections and two minor fixes above;
- Django or application scaffolding, database models, API, or UI;
- Carrefour, Unes, Pam, Lidl, or any other retailer;
- a full catalog crawl, price-history job, or any increase in sampled product count beyond what the unchanged 25-request budget allows;
- location/postcode entry, store selection, account creation, login, cart, checkout, or loyalty flows;
- CAPTCHA solving, WAF evasion, proxy rotation, user-agent rotation, or mobile-app reverse engineering;
- requesting any robots-disallowed path;
- legal conclusions, publication, deployment, retailer contact, or monetization work;
- commits, pushes, or repository initialization;
- creating Step 0.2 artifacts or any successor prompt.

## Network, external-action, and cost budget

Unchanged from the original prompt. This fix does not widen access.

| Item | Authorized limit |
|---|---|
| Default tests | Zero network; must pass with sockets blocked |
| Fix live probe | **One** manually gated invocation; maximum **25** HTTP requests total; Esselunga-owned hosts only |
| Concurrency | 1 |
| Minimum interval | 2 seconds, or longer if the server requires it |
| Accounts / credentials | None |
| Exact addresses / customer data | None |
| External writes / mutations | None; GET/HEAD only |
| Third-party services | None |
| Direct monetary cost | EUR 0 |

Use a new output root, `.local/esselunga-step-00-01-02`. Mandatory stop conditions are unchanged: 401, 403, 429, CAPTCHA/challenge marker, protected/login/checkout redirect, robots disallow, explicit automated-access denial, unexpected request fan-out, or exhausted budget. A stop condition is a result to classify, never a retry target.

Re-fetch `robots.txt` at the start of the new run and honour the policy captured **at that time**, not the policy captured in the previous cycle.

## Mandatory verification

Run and record exact output:

```powershell
python --version
python -m compileall -q experiments tests
python -m unittest discover -s tests -p "test_esselunga_spike.py" -v
python experiments/esselunga/probe.py --help
python experiments/esselunga/probe.py --offline
git status
```

Then, in addition to every check the original prompt required:

1. Recompute SHA-256 for the original prompt pair, this fix prompt pair, and every tracked fixture/evidence file.
2. Prove the default suite makes zero network requests with socket creation blocked or monkeypatched to fail.
3. Prove ungated live mode refuses before any network access or output creation.
4. Prove request 26 is impossible with `--max-requests 25` and an offline fake transport.
5. Prove the corrected robots matcher keeps a `*`-disallowed path disallowed in the presence of a substring-colliding third-party user-agent group (A-003).
6. Prove, against the real captured shell body in `.local/esselunga-step-00-01-01/responses/05-landing.body`, that corrected discovery selects the first-party bundle within the static-asset cap (A-001).
7. Prove a context indicator is captured from a redirect hop (A-005).
8. Re-prove every original stop condition: robots disallow, 401/403/429, CAPTCHA, protected redirect, out-of-host redirect, missing location, oversized body, transport error, budget exhaustion — each stopping once with no retry.
9. Run the one allowed live invocation only after all offline checks pass:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA = '1'
python experiments/esselunga/probe.py --live --max-requests 25 --output-root .local/esselunga-step-00-01-02
Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA
```

10. Re-run the complete offline suite after the live run.
11. Scan tracked files and local evidence for credential-like assignments, cookies, tokens, exact addresses, and raw payloads; record the exact command and match counts.
12. Record `git status` and confirm nothing was staged, committed, or initialized.
13. Report every warning, skip, failed attempt, retry, dependency change, and network request.

If the live run encounters a stop condition, stop and classify from the available evidence. Do not rerun live.

## Required handoff

1. Create `docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md` from `docs/summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md`.
2. Record evidence for A-001 through A-005 and for every preserved original requirement R1–R9 and criterion AC1–AC8, plus exact commands and results, all prompt and fixture hashes, the full request ledger, **requests used versus authorized**, the **termination condition of the run**, every internal discovery cap, the re-derived source-result classification, warnings, failures, unresolved risks, direct cost, external actions, and worktree state.
3. Add a dated fix-cycle section to `docs/research/00-01-esselunga-online-data-spike.md` correcting the A-002 misstatements. Do not silently rewrite the original cycle's evidence: the original text stays, and the correction is additive and dated.
4. Update `IMPLEMENTATION_STATUS.md` as a current snapshot only: set cycle `00-01-02` to `AUDIT_PENDING`, link this prompt, the fix summary, and the paired fix audit prompt, record the source result as an implementation claim, and name the independent fix audit as the next authorized action.
5. Stop. Do not mark Step 0.1 complete, grant a green flag, perform the audit, write the audit report, create Step 0.2 artifacts, or implement any successor.

## Final response

Lead with the corrected technical outcome and its re-derived source-result classification, stating plainly whether the first-party application bundle changed the picture. State that independent fix audit is pending. Link the research report, fix summary, probe, and tests. Report exact offline and live verification, HTTP requests used against the authorized ceiling, the run's termination condition, any stop condition, price scope demonstrated, direct cost, account/credential/external actions, and Git state. Do not describe the source as approved, official, complete, stable, or commercially reusable.
