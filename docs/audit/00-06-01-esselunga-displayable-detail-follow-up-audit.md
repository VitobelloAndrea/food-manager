---
artifact: audit_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.6"
step_name: "Esselunga displayable-detail follow-up experiment"
cycle: "initial"
status: "READY"
created_on: "2026-09-08"
implementation_prompt: "docs/prompt/00-06-01-esselunga-displayable-detail-follow-up.md"
implementation_summary: "docs/summary/00-06-01-esselunga-displayable-detail-follow-up.md"
audit_report: "docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit-report.md"
---

# Audit prompt — Step 0.6: Esselunga displayable-detail follow-up experiment

## Audit objective and independence

Act as a skeptical independent reviewer in a fresh chat or independent agent where practical. Determine whether the Step 0.6 implementation executed the exact new, bounded experiment authorized by operator decision A, whether its evidence is reproducible and policy-compliant, and whether its source-result classification follows from the observed responses.

Step 0.6 is a new step. Step 0.1 must remain COMPLETE with audit PASS and source result NOT_FEASIBLE; do not reopen or rewrite it. Treat the implementation summary and research report as claims, not proof. Do not repair defects during the audit. Keep the workflow verdict separate from the source-result classification. A correctly executed negative experiment may earn audit PASS while leaving the next source step gated.

The audit must make zero live HTTP requests. Independently audit the implementation's one allowed live invocation from retained local evidence, hashes, code, tests, and hostile offline checks. Do not make a request to turn a negative result positive.

## Required reading

Read completely before judging:

1. AGENTS.md
2. WORKFLOW.md
3. IMPLEMENTATION_PLAN.md
4. IMPLEMENTATION_STATUS.md
5. docs/prompt/00-06-01-esselunga-displayable-detail-follow-up.md
6. this audit prompt
7. docs/summary/00-06-01-esselunga-displayable-detail-follow-up.md
8. docs/research/00-06-01-esselunga-displayable-detail-follow-up.md
9. docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md
10. docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md
11. docs/research/00-01-esselunga-online-data-spike.md, including its dated correction
12. OBJECTIVE.md, PLAN.md, and GROCERY_DATA_FEASIBILITY.md, especially Esselunga source/access/location rules
13. every new source/test/fixture/report file, .gitignore, the new .local/esselunga-step-00-06-01/ evidence metadata, and the prior Step 0.1 evidence only as needed for integrity comparison

## Preconditions

- Confirm the implementation and audit prompts existed before implementation, have matching IDs/paths/cycle, and their SHA-256 hashes match the implementation-start record.
- Confirm IMPLEMENTATION_STATUS.md says Step 0.6 is AUDIT_PENDING, links the implementation prompt, summary, and this audit prompt, preserves Step 0.1 COMPLETE, and names the audit as the next action.
- Confirm the new summary, research report, and evidence root exist and no Step 0.6 audit report already grants a verdict.
- Set status to AUDIT_IN_PROGRESS before substantive audit work.
- Inspect the worktree and separate Step 0.6 changes from unrelated work and prior Step 0.1 artifacts.
- Confirm no prior prompt, finalized summary, audit report, research evidence, or prior .local/ evidence was edited.
- Confirm the audit makes zero network requests and uses no account, credential, address, postcode, store selection, or external service.

## Requirement and acceptance matrix

| ID | Independent audit evidence/check | Pass condition |
|---|---|---|
| R1 | Inspect the new probe CLI, gate, request-budget code, and offline tests; attempt ungated live mode with transport construction instrumented. | Offline/replay exists; exact gate is required; one invocation cannot exceed 10 requests; each fixed code is attempted at most once |
| R2 | Reconstruct request order from the manifest and inject robots disallow, 401/403/429, CAPTCHA/challenge, protected/out-of-host/abnormal redirect, abnormal response, transport, and budget cases into audit-only fakes. | Robots is request 1; every stop is immediate and no-retry; no disallowed or unauthorized live request appears |
| R3 | Reconcile every request path, method, code, host, query/fragment state, redirect, and response class against the prompt and local evidence. | Only robots plus the five specified GET detail paths and permitted same-host redirect hops were requested; no POST or protected flow occurred |
| R4 | Feed hostile structured detail payloads and candidate values through the parser; inspect scope, UTC, provenance, identity, price, availability, and duplicate handling. | Only complete positive Decimal EUR candidates with explicit scope/provenance are accepted; absence/invalidity never becomes price zero or availability |
| R5 | Recompute all local payload/body hashes and byte counts; inspect manifest fields and result metadata. | Request ledger, evidence files, hashes, requests_used, requests_authorized, cache state, parser version, stop reasons, and termination reconcile exactly |
| R6 | Block socket creation, socket.connect, and DNS resolution while running all default tests/replay; inspect fixture origin, size, and tracked files. | Tests/replay are deterministic and network-free; only synthetic/minimized data is tracked; no raw catalog/body is committed |
| R7 | Reconstruct the research report from source code and local evidence, checking environment, code basis, counts, failures, warnings, costs, and unsupported claims. | Report is complete, exact, and honest; no official-support, permission, stability, completeness, stock, or commercial-reuse claim is made |
| R8 | Exercise exact, case-insensitive, proper-prefix, longest-match, wildcard fallback, and generic collision robots groups, including a shorter token such as food. | A-008 is either closed by unguarded proper-prefix behavior or explicitly documented/tested as a deliberate threshold policy; wildcard behavior is not silently weakened |
| R9 | Search the implementation and report for route-literal/token counts and reproduce any extraction independently. | Every reported count states its exact extraction expression and normalization/uniqueness semantics, or the artifacts explicitly state no bundle extraction was performed |
| R10 | Independently apply all four fixed source-result definitions to the actual evidence before rereading the implementation conclusion. | Exactly one conservative classification is justified and the report/summary/status agree; the artifacts distinguish no observed price from no public price existing |
| AC1 | Run the complete offline suite and replay under an outer socket/DNS denial harness. | Zero attempted external connections and all expected offline checks pass |
| AC2 | Exercise the exact gate, request 11, pacing/concurrency, robots-first ordering, fixed-code deduplication, redirects, and all stop fakes. | Every guard is structural, sequential, bounded, and no-retry |
| AC3 | Independently reconcile manifest, research report, summary, result, and local evidence. | Exact agreement on code order, counts, times, methods, paths, hashes, statuses, cache, used/authorized budget, and termination; no sensitive values |
| AC4 | Revalidate every accepted candidate, or the complete set when small, and inspect rejected cases. | Identity, name, positive Decimal EUR, UTC, explicit online scope, and provenance all hold; invalid cases fail closed |
| AC5 | Select the source result independently. | Classification is defensible from direct evidence; positive classification is not required for audit PASS |
| AC6 | Map every required offline case to assertions and add audit-only hostile inputs outside tracked source. | Required ordinary, malformed, safety, policy, budget, robots, redirect, and stop behavior is actually asserted |
| AC7 | Inspect dependencies, filesystem, external-action evidence, and all new artifacts for credentials, customer data, paid services, bypass tools, POSTs, and mutations. | Direct cost is EUR 0 and every prohibited action is absent |
| AC8 | Enumerate changed files and current workflow artifacts. | Only the authorized new-step implementation/summary/research/status paths changed; no prior artifact, successor, or unrelated retailer work changed |
| AC9 | Recheck status, summary, prompt links/hashes, and Step 0.1 state. | Summary exists, status transition is correct, Step 0.1 remains COMPLETE, and no Step 0.2/successor/fix pair was created by implementation |

## Mandatory audit work

1. Inspect actual source, tests, fixtures, manifests, results, and status changes; do not accept comments or the summary as proof.
2. Recompute both new prompt hashes and all tracked/new local evidence hashes.
3. Run the exact offline commands from the implementation prompt with outbound sockets and DNS blocked.
4. Use temporary audit-only fakes to exercise gate, budget, robots ordering/matching, fixed code order, pacing, redirects, stop conditions, parser validation, duplicate identity, and manifest/result behavior.
5. Confirm the live evidence contains only the permitted host, methods, endpoint classes, code order, and request ceiling. Do not infer permission from a robots Allow.
6. Inspect local evidence without copying raw bodies, cookies, tokens, headers, or addresses into the audit report.
7. Reconcile all counts, UTC times, payload hashes, response/status/content classes, candidate fields, scope, warnings, failed attempts, retries, and classification.
8. Scan new source, reports, tracked fixtures, and local evidence for credentials, cookies, session IDs, tokens, exact addresses, headers, paid SDKs, proxy/CAPTCHA code, other retailers, and application scaffolding.
9. Confirm direct cost, account/terms actions, external mutations, repository state, and the zero-live-request audit boundary.

Run at minimum with the version-checked interpreter recorded by the implementation:

    & $python --version
    & $python -m compileall -q experiments tests
    & $python -m unittest discover -s tests -p 'test_esselunga_displayable_detail_followup.py' -v
    & $python experiments/esselunga/displayable_detail_followup.py --help
    & $python experiments/esselunga/displayable_detail_followup.py --offline
    git status --short --untracked-files=all

Do not run the live command. The implementation allowance was one manually gated invocation of at most 10 GET requests. Audit evidence must remain offline.

## Source-result classification audit

Choose exactly one independently:

- CONNECTOR_CANDIDATE: at least 10 distinct valid EUR-price records in one coherent public online scope plus bounded discovery/pagination, without a disallowed/protected dependency.
- PARTIAL_PUBLIC_ONLY: at least one reproducible valid public online price, but material coverage/discovery/context limits remain.
- BLOCKED_BY_CONTEXT: useful current price requires a prohibited/protected location/session route or a current context stop occurred.
- NOT_FEASIBLE: no reproducible current product price appeared in the permitted public responses sampled by this bounded experiment.

The classification describes the evidence actually observed. It is not a legal, permission, official-support, stability, completeness, physical-stock, or commercial-reuse judgment.

## Finding severity

- BLOCKING: violates a requirement/criterion, exceeds access/cost limits, bypasses controls, requests a disallowed path, leaks credentials/customer/address data, fabricates price/scope, edits a frozen prior artifact, or makes the result unreliable.
- MAJOR: material correctness, evidence, or classification defect requiring correction before downstream work.
- MINOR: bounded issue that does not invalidate the experiment or its safety.
- NOTE: observation or accepted residual risk.

## Verdict rule

Return PASS only if R1–R10 and AC1–AC9 pass, no blocking/major finding remains, the request/evidence record is honest and reproducible, and the source classification is defensible. A PASS may accompany a negative source classification.

Return FAIL for any failed criterion, access/cost/privacy violation, missing material evidence, fabricated or unsupported data/scope, incorrect classification, non-offline default suite, undisclosed side effect, or unauthorized scope.

Return BLOCKED only when missing evidence or external state prevents a defensible workflow verdict. A negative Esselunga response is not itself an audit blocker when the bounded experiment demonstrates and classifies it correctly.

## Required outputs and routing

Write docs/audit/00-06-01-esselunga-displayable-detail-follow-up-audit-report.md from docs/audit/AUDIT_REPORT_TEMPLATE.md. Record workflow verdict and source classification separately, with exact evidence, discrepancies, request count, warnings, cost, zero audit requests, and residual risk.

If the audit verdict is PASS and the source result is CONNECTOR_CANDIDATE or PARTIAL_PUBLIC_ONLY:

1. Mark Step 0.6 COMPLETE, grant its green flag, and link this report in IMPLEMENTATION_STATUS.md.
2. Update the plan/status routing so the Step 0.2 gate is satisfied only as stated by IMPLEMENTATION_PLAN.md.
3. Create the Step 0.2 prompt pair only if that plan gate is actually satisfied; do not implement Step 0.2.

If the audit verdict is PASS and the source result is BLOCKED_BY_CONTEXT or NOT_FEASIBLE:

1. Mark Step 0.6 COMPLETE with its green flag and negative source result.
2. Keep Step 0.2 GATED, record the exact reason, and request a new explicit operator routing decision because the mandatory Esselunga question remains unresolved.
3. Create no Step 0.2 or other successor pair and do not silently remove Esselunga.

If the audit verdict is FAIL, mark Step 0.6 FIX_REQUIRED and create the next numbered Step 0.6 fix pair covering every blocking/major finding and all original regression criteria. Do not repair defects during the audit.

If the audit verdict is BLOCKED, record the exact evidence/external blocker, grant no green flag, and create no successor/fix artifact unless the workflow explicitly requires a new evidence cycle.
