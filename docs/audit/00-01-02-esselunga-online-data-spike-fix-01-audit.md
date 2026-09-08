---
artifact: audit_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "fix-01"
status: "READY"
created_on: "2026-09-07"
implementation_prompt: "docs/prompt/00-01-02-esselunga-online-data-spike-fix-01.md"
implementation_summary: "docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md"
audit_report: "docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md"
---

# Audit prompt — Step 0.1 fix-01: Esselunga public online-data feasibility spike

## Audit objective and independence

Act as a skeptical data-ingestion and web-source auditor in a fresh chat or independent agent. Determine whether cycle `00-01-02` actually corrected findings A-001 through A-005 of [the failed audit report](00-01-01-esselunga-online-data-spike-audit-report.md), whether every original requirement and acceptance criterion still holds, and whether the re-derived source-result classification follows from reproducible evidence.

Treat the fix summary and the corrected research report as claims. Inspect code, fixtures, both cycles' local evidence, and actual behaviour. Do not repair defects. Keep the workflow verdict separate from the source result: a correctly executed negative experiment may earn audit `PASS` while still blocking Step 0.2 pending an operator decision.

Note the specific failure mode this cycle exists to correct: the previous cycle concluded `NOT_FEASIBLE` without ever fetching the first-party application bundle its own discovery had found, while 10 of 25 authorized requests went unused, and then misdescribed why. Be correspondingly hostile about whether the corrected run genuinely exhausted its authorized method, and about whether its disclosure matches what the code actually does.

## Required reading

Read completely before judging:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. `docs/prompt/00-01-01-esselunga-online-data-spike.md` — the original frozen prompt; R1–R9 and AC1–AC8 remain binding
6. `docs/audit/00-01-01-esselunga-online-data-spike-audit.md`
7. `docs/summary/00-01-01-esselunga-online-data-spike.md`
8. `docs/audit/00-01-01-esselunga-online-data-spike-audit-report.md`
9. `docs/prompt/00-01-02-esselunga-online-data-spike-fix-01.md`
10. this audit prompt
11. `docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md`
12. `docs/research/00-01-esselunga-online-data-spike.md`, including the dated fix-cycle correction
13. `GROCERY_DATA_FEASIBILITY.md`, especially §105–109, §221, §658, scraping rules, location semantics, and legal limitations
14. every file under `experiments/esselunga/`, `tests/test_esselunga_spike.py`, `.gitignore`, and both local evidence roots referenced by the summaries

## Preconditions

- Confirm `IMPLEMENTATION_STATUS.md` says cycle `00-01-02` is `AUDIT_PENDING` and links the fix prompt, fix summary, and this audit prompt.
- Confirm no fix audit report already grants a verdict.
- Recompute SHA-256 of the fix prompt pair and compare with the implementation-start values. A silent prompt change is `BLOCKING`.
- Recompute SHA-256 of the original prompt pair: implementation `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7`, audit `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D`. Any change is `BLOCKING`.
- Confirm the original summary and the original audit report are unmodified, and that `.local/esselunga-step-00-01-01/` evidence is intact.
- Set current status to `AUDIT_IN_PROGRESS` before substantive audit work.
- Inspect the worktree and separate fix-cycle changes from pre-existing and prior-cycle changes.
- Confirm no commit, push, or repository initialization occurred without explicit user authorization.

## Finding-correction matrix

| Finding | Independent audit evidence/check | Pass condition |
|---|---|---|
| A-001 | Replay the corrected `discover_targets()` and `run_live()` selection against the real captured shell body from **both** cycles. Independently enumerate every static asset the shell references, and determine which the corrected code would fetch and in what order. Then read the new live manifest. | The first-party application bundle is selected within the static-asset cap and **was actually requested** in the new run; the new ledger shows the run either exhausted its authorized budget or terminated for a disclosed, defensible reason; vendor libraries no longer crowd out first-party assets |
| A-002 | Compare the corrected report and fix summary against the code's actual caps and the new manifest. Grep the code for every internal limit and check each is disclosed. | The real mechanism of the previous omission is stated correctly; every internal cap (`static_count`, `page_count`, candidate limit) is disclosed; requests-used-versus-authorized and the termination condition appear in both the method section and the manifest; the original cycle's text was corrected additively and by dated section, not silently rewritten |
| A-003 | Construct hostile robots files in which a `*` group disallows a path and an unrelated group named `food`, `man`, `search`, `personal`, or `research` allows everything. Also test exact-match, proper-prefix, longest-match, case-insensitivity, and no-match fallback to `*`. | The `*` group is never suppressed by a substring-colliding third-party group; a disallowed path stays disallowed; the standard equality/proper-prefix rule is implemented; original robots tests still pass |
| A-004 | Inspect whether robots is evaluated pre- or post-sanitisation, and whether the chosen behaviour is documented and asserted. | Query-scoped rules are either honoured or the vacuity invariant is explicitly documented and tested; the choice is stated, not left implicit |
| A-005 | Feed a redirect chain through a context-gated intermediate URL with instrumented fakes and inspect the recorded indicators and manifest. | Context indicators are captured from redirect hops as well as final URLs and appear in the manifest |

## Preserved requirement and acceptance matrix

Re-verify every original requirement and criterion independently. Do not accept the previous audit's pass results as still valid — the code changed.

| ID | Independent audit evidence/check | Pass condition |
|---|---|---|
| R1 | Inspect the CLI and run gate/budget tests with a fake transport. Attempt live mode without the environment variable and configure more than 25 requests. | Offline/replay exists; ungated live refuses before socket access and before output creation; the ceiling cannot be exceeded; the fix cycle performed at most one live invocation |
| R2 | Inspect robots evaluation and request ordering. Inject disallow, 401, 403, 429, CAPTCHA, protected redirect, out-of-host redirect, missing location, oversized body, and transport error while counting attempts. | Robots is fetched first; each condition stops the run once without retry, fallback, or identity change; no disallowed live path appears in either ledger |
| R3 | Trace every parsed field from fixture and local hashed evidence through the parser. Count distinct accepted candidates. Independently confirm whether the application bundle exposed a catalog/price contract, and whether any such contract was pursued only within permitted, robots-allowed, unprotected routes. | Records and field counts are supported; missing fields remain null; no completeness or availability overclaim; no protected or disallowed dependency was introduced while chasing the bundle |
| R4 | Feed valid Italian decimal, international decimal, zero, negative, missing, malformed, float, non-finite, and contradictory-price cases into the contract. Inspect timestamp, scope, and provenance validation. | Only valid positive `Decimal` EUR candidates are accepted; identity, scope, time, and provenance cannot be omitted or invented |
| R5 | Recompute payload and fixture hashes for both cycles and reconcile both manifests. Search all tracked and local evidence for cookies, tokens, headers, address values, and unredacted bodies. | Counts, hashes, times, and status classes reconcile; no secret, session, or personal-address leakage; manifest fields are complete and now include requests-used and termination condition |
| R6 | Disable socket creation and rerun all tests and replay. Inspect fixtures for size, origin, minimization, and coverage. | Default suite is deterministic and network-free; fixtures remain minimized and synthetic; no full raw catalog is tracked |
| R7 | Reconstruct the corrected report from request and evidence data and compare every numeric, field, scope, cap, and maintenance claim. | Method and results are reproducible; failed attempts and internal limits disclosed; no unsupported legality, stability, permission, or stock claim |
| R8 | Apply the four fixed definitions independently to this cycle's evidence before re-reading the implementation's conclusion. | Exactly one conservative classification is justified and matches report, summary, and status |
| R9 | Inspect summary, status, and artifact paths, and any change outside authorized scope. | Summary follows the template; status transition is correct; original cycle artifacts and evidence are unmodified; no successor, other retailer, or app scaffold exists |
| AC1 | Block sockets during the complete default test and replay commands. | Zero attempted external connections; all expected offline checks pass |
| AC2 | Exercise the environment gate, interval and concurrency configuration, request 26, robots, redirect, and stop codes with instrumented fakes. | Every guard is enforced structurally, not by documentation alone |
| AC3 | Independently reconcile the new request ledger, report, and summary, and scan for sensitive content. | Exact agreement and no prohibited data |
| AC4 | Revalidate every accepted candidate, or a statistically sufficient sample if the count is large. | Each satisfies key, name, positive `Decimal` EUR, UTC time, explicit online scope, and provenance; invalid records are excluded with explicit reasons |
| AC5 | Choose the source result independently before re-reading the implementation's conclusion. | The auditor's classification agrees, or the discrepancy becomes a finding; a positive outcome is not required for pass |
| AC6 | Map test cases to the original required matrix, plus the new A-001/A-003/A-005 regression tests, and add temporary audit-only hostile inputs. | Every required case is exercised and assertions prove behaviour, not merely exit success |
| AC7 | Inspect dependency, configuration, filesystem, and external-action evidence; scan for vendor SDKs, proxies, CAPTCHA services, credentials, account data, Git metadata, and deployment. | Direct cost EUR 0 and every prohibited action absent |
| AC8 | Enumerate changed files and current workflow artifacts. | Only authorized scope changed; state is correct; no report, successor, or further fix pair was pre-created by the implementation role |

## Mandatory audit work

1. Inspect actual source and tests. Do not accept function names, comments, type hints, the report, or the summary as proof.
2. Recompute all four prompt hashes and every tracked fixture and evidence hash.
3. Run the exact offline commands from the fix prompt with outbound sockets blocked.
4. Write temporary audit-only tests from outside tracked source that instrument HTTP calls and independently exercise discovery ordering, request budget, ordering, interval and concurrency, redirect, robots, stop conditions, price, scope, context indicators, and manifest behaviour.
5. Confirm no source path was requested contrary to the robots decision captured at that time, in **either** cycle. Do not infer permission from robots `Allow`.
6. Independently diff the two cycles' manifests and explain every difference in request count, path class, and outcome.
7. Inspect local gitignored evidence only as necessary. Do not copy raw bodies, cookies, tokens, or address data into the audit report.
8. Reconcile all reported counts, timestamps, hashes, parsed records, field coverage, caps, warnings, failures, retries, and classification.
9. Scan for credentials, cookies, session identifiers, tokens, exact addresses, paid SDKs or services, third-party scraping vendors, proxy or CAPTCHA code, other retailers, and unauthorized application scaffolding.
10. Confirm exact direct cost, account and terms state, external mutations, and version-control state.

Run at minimum:

```powershell
python --version
python -m compileall -q experiments tests
python -m unittest discover -s tests -p "test_esselunga_spike.py" -v
python experiments/esselunga/probe.py --help
python experiments/esselunga/probe.py --offline
git status
```

### Audit live allowance

The auditor may perform at most one manually gated, sequential live invocation with a hard total of **10 HTTP requests**, only to Esselunga-owned hosts, only if current robots and source behaviour permit it, and only if a defensible verdict genuinely requires current state. Use a separate local output root. Fetch robots first. Stop immediately on 401, 403, 429, CAPTCHA or challenge content, protected redirect, disallow, or abnormal response. Do not retry or widen access.

The audit does not need to force a live rerun when the implementation's evidence is complete, internally consistent, and reproducible offline. Never make extra requests to turn a negative result positive, and never make them to second-guess a stop condition the implementation correctly honoured.

If used:

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA = '1'
python experiments/esselunga/probe.py --live --max-requests 10 --output-root .local/esselunga-step-00-01-02-audit
Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA
```

Record the exact audit request count, UTC window, status and content classes, stop condition, and cost.

## Source-result classification audit

Choose exactly one independently:

- `CONNECTOR_CANDIDATE`: at least 10 distinct valid EUR-price records in one coherent public online scope, plus bounded discovery/pagination, with no disallowed or protected dependency.
- `PARTIAL_PUBLIC_ONLY`: at least one reproducible valid public online price, but material coverage, discovery, field, or context limits.
- `BLOCKED_BY_CONTEXT`: a useful current price requires a prohibited or protected location/session route, or triggers a stop condition.
- `NOT_FEASIBLE`: no reproducible current product price is available on the permitted public surface.

If evidence falls between classifications, select the more conservative one and explain why. The classification describes the evidence at audit time. It is not a judgment that scraping is licensed, supported, or stable. A `PASS` never upgrades it and a `FAIL` never downgrades it.

## Finding severity

- `BLOCKING`: violates an R/AC, exceeds access/cost limits, bypasses controls, contacts a disallowed path, leaks credentials/customer/address data, fabricates a price or scope, silently changes a frozen artifact or prior-cycle evidence, or makes the result unreliable.
- `MAJOR`: material parser, evidence, disclosure, or classification defect requiring correction before Step 0.2.
- `MINOR`: bounded defect that does not alter the experiment conclusion or safety.
- `NOTE`: observation or accepted residual risk.

## Verdict rule

Return `PASS` only if A-001 through A-005 are genuinely corrected, R1–R9 and AC1–AC8 all pass, no blocking or major finding remains, the request and evidence record is honest and reproducible, and the source classification is defensible. A `PASS` may accompany any of the four source classifications, including an unchanged `NOT_FEASIBLE`.

Return `FAIL` for any failed criterion, an uncorrected or superficially corrected finding, an access-control/policy/cost violation, missing material request evidence, fabricated or unsupported data or scope, an incorrect classification, a non-offline default suite, an undisclosed side effect, modification of prior-cycle frozen artifacts or evidence, or unauthorized scope.

Return `BLOCKED` only when missing evidence or external state prevents a defensible workflow verdict. Esselunga being technically inaccessible is not itself an audit blocker when the experiment demonstrates and classifies that result correctly.

## Required outputs and routing

Write `docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md` from `docs/audit/AUDIT_REPORT_TEMPLATE.md`. Record the audit verdict and source classification separately, with exact evidence, discrepancies, request count, warnings, cost, and residual risk. Explicitly state, finding by finding, whether A-001 through A-005 are closed.

If the verdict is `PASS` and the source result is `CONNECTOR_CANDIDATE` or `PARTIAL_PUBLIC_ONLY`:

1. Mark Step 0.1 `COMPLETE`, grant the green flag, and link the report in `IMPLEMENTATION_STATUS.md`.
2. Create both `docs/prompt/00-02-01-carrefour-online-data-spike.md` and `docs/audit/00-02-01-carrefour-online-data-spike-audit.md` from the current templates, consistent with Step 0.2 in `IMPLEMENTATION_PLAN.md`. Carry forward the corrected robots matcher and discovery-ordering lessons as explicit requirements.
3. Mark Step 0.2 `READY`; do not implement it.

If the verdict is `PASS` and the source result is `BLOCKED_BY_CONTEXT` or `NOT_FEASIBLE`:

1. Mark Step 0.1 `COMPLETE` with its green flag and the negative source result.
2. Keep Step 0.2 `GATED` and record that an explicit operator decision is required because Esselunga is mandatory. State plainly that the negative result now rests on a method that was carried to the edge of its authorized budget.
3. Create no successor prompt pair and do not silently remove Esselunga.

If the verdict is `FAIL`:

1. Mark Step 0.1 `FIX_REQUIRED` and link the report.
2. Create `docs/prompt/00-01-03-esselunga-online-data-spike-fix-02.md` and `docs/audit/00-01-03-esselunga-online-data-spike-fix-02-audit.md` covering every blocking and major finding plus all original criteria.
3. Do not repair the implementation during the audit.

If the verdict is `BLOCKED`, record the exact evidence or external blocker, grant no green flag, and create no successor.
