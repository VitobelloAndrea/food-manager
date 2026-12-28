---
artifact: chat_start_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.7"
step_name: "Esselunga authenticated web-catalogue discovery experiment"
cycle: "initial"
status: "READY_FOR_AUDIT"
created_on: "2026-09-09"
implementation_prompt: "docs/prompt/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
implementation_summary: "docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
research_report: "docs/research/00-07-01-esselunga-authenticated-web-catalogue-discovery.md"
audit_prompt: "docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md"
expected_audit_report: "docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit-report.md"
---

# Starting prompt — Step 0.7 independent audit and Chrome-repeat routing

Work as the fresh independent auditor for the Food Manager repository at:

`C:\Users\andrea.vitobello\food-manager`

Execute only the independent audit of Step 0.7 cycle `00-07-01`. Do not rerun the live preparation or discovery, open Edge or Chrome, access browser-profile contents, fix the implementation, or implement another step.

The operator has supplied important post-implementation context and a routing decision:

- the Esselunga page opened in Edge, but the operator could not complete login because the page produced errors;
- the operator wants the bounded experiment repeated in installed Chrome in a new, separately authorized cycle after this independent audit;
- this statement is operator context, not proof of the cause of the errors and not authority to retry the consumed `00-07-01` invocation during the audit.

Preserve that distinction. Audit the completed Edge attempt exactly as recorded. Do not relabel an unverified login error, infer that Chrome will work, or weaken the original one-use/no-retry rule. A future Chrome attempt requires a new frozen implementation/audit pair, fresh evidence paths and one-use markers, and an authorized workflow state after this audit is routed.

## Start here

Before substantive audit work, read completely:

1. `AGENTS.md`, `WORKFLOW.md`, `IMPLEMENTATION_PLAN.md`, and `IMPLEMENTATION_STATUS.md`;
2. `docs/prompt/00-07-01-esselunga-authenticated-web-catalogue-discovery.md`;
3. `docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit.md`;
4. `docs/summary/00-07-01-esselunga-authenticated-web-catalogue-discovery.md`;
5. `docs/research/00-07-01-esselunga-authenticated-web-catalogue-discovery.md`;
6. every additional project, evidence, terms, and primary-source item listed under **Required reading** in the audit prompt;
7. every new Step 0.7 source, test, dependency, and sanitized-evidence metadata file;
8. `docs/audit/AUDIT_REPORT_TEMPLATE.md`.

Treat the implementation summary, research report, classifications, hashes, and prior conclusions as claims rather than proof. Inspect the complete worktree and preserve all unrelated changes, especially the independently audited Step 0.6 artifacts and prior `.local` evidence.

Before auditing, confirm:

- Step 0.1 is `COMPLETE` with audit `PASS` and source result `NOT_FEASIBLE`;
- Step 0.6 is `COMPLETE` with audit `PASS` and source result `BLOCKED_BY_CONTEXT`;
- Step 0.7 is `AUDIT_PENDING` with implementation source result `BLOCKED_BY_PROTECTION`;
- Step 0.2 remains `GATED`;
- a fresh independent Step 0.7 audit is the sole currently authorized action;
- `docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit-report.md` does not already exist.

An unexplained state or artifact conflict is blocking. Move Step 0.7 from `AUDIT_PENDING` to `AUDIT_IN_PROGRESS` before substantive audit work.

## Frozen and handoff hashes

Recompute and reconcile at least these SHA-256 values:

| Artifact | Required SHA-256 |
|---|---|
| Step 0.6 implementation prompt | `374EEDB60C40A8CB4B06C9A2C9E640084662FC033D03A61FF12C8D5E166F1D0E` |
| Step 0.6 audit prompt | `F190A0A281F27080437EE5F45916DE31B99047B11E2E87F198D1BDBAB81C0AB2` |
| Step 0.7 implementation prompt | `B465482C30F76E5565E2DE4903B105197FB5E3DA72B2291FB7B206314D7DF515` |
| Step 0.7 audit prompt | `7E3BF46799A69AF0FAE4C0E8B3BB3A3E342759A1F3F1F873981DE1E39AEEF2B0` |
| Final implementation source | `998CF38CB9C0583EE2392FF224C3703414112044A64D47AF0C09BE924006B699` |
| Final test source | `6DE65108623D7AEE6AC1419879D9AC602B9DFE3C14C2ECB15B13584A7982DD66` |
| Direct requirement file | `CFA2186C0470FEAC813F1AC67C71E54A53021EC949026946255874958D245E82` |
| Preparation invocation marker | `B9A43CC42CC0DA6FF103368BFF32D1697023637C6168FF1BC4761340097BDFFE` |
| Preparation manifest | `4E83591F22105B572BB689809AA557B73CAB70C2C19BB907FD9D6F297D518D79` |
| Implementation-result metadata | `3CFC2611AABABFCC547758446488F95CD1FEA085BA2557D970F32BCC57DCB461` |

The operator-supplied sales-conditions text, if still available at the path named in the implementation prompt, must be exactly 18,131 bytes with SHA-256 `FEF9AF40F84D9C879CA9EC934A82B0C01B8C787310DB22063A842B726F15830A`. Its absence does not authorize a network fetch or live run. Do not edit a frozen or finalized artifact to make a hash match.

## Audit focus

Execute every requirement, acceptance criterion, hostile check, privacy check, reconciliation, and verdict rule in the frozen audit prompt. In particular, independently verify:

- the exact one-use preparation state and absence of a discovery invocation;
- robots-first behavior, 22 dispatched GETs, zero redirects, 102 pre-dispatch blocks, zero automated actions/pages/candidates, peak passive concurrency 13, and zero live retries;
- the `unexpected_state_changing_behavior` stop on a blocked first-party catalogue-listing POST and whether `BLOCKED_BY_PROTECTION` is the only defensible frozen classification;
- that the implementation does not claim successful authentication, session reuse, an observed price scope, batch/pagination support, or a numeric weekly request estimate;
- evidence minimization, profile non-traversal, secret/privacy guards, path containment, request budgets, offline defaults, dependency isolation, and direct cost of exactly EUR 0;
- Step 0.6 findings A-011, A-012, and A-013 and every R1–R10 / AC1–AC10 criterion;
- that the operator's newly reported login difficulty is recorded only as contextual testimony and does not retroactively change the sanitized evidence.

Run the audit prompt's exact local compile, offline test, synthetic replay, static scan, inventory, hash, and hostile-boundary checks. The audit must make zero network requests and launch no browser or browser process.

## Hard boundaries

- Do not invoke `--prepare-profile` or `--discover`, clear/replace a one-use marker, or retry in Chrome or Edge.
- Do not traverse, list, inspect, export, hash, copy, or delete `%LOCALAPPDATA%\FoodManager\esselunga-step-00-07-01-browser-profile\`.
- Do not inspect or reuse the operator's normal browser profile.
- Do not repair code/tests or alter the frozen implementation prompt, paired audit prompt, finalized research/summary, prior evidence, or Step 0.1/0.6 artifacts.
- Do not capture or print credentials, 2FA values, cookies, tokens, storage state, headers, bodies, personal URLs, addresses/postcodes, or customer/account data.
- Do not make network requests, download a browser, acquire dependencies, create accounts, accept terms, contact Esselunga, incur cost, commit, push, deploy, or publish.
- Do not create or execute the future Chrome-repeat cycle during this audit. The operator's decision must be carried forward through the audit verdict and a later prompt-pair preparation step.

## Verdict, routing, and Chrome-repeat handoff

Write the independent report to:

`docs/audit/00-07-01-esselunga-authenticated-web-catalogue-discovery-audit-report.md`

Return exactly `PASS`, `FAIL`, or `BLOCKED` under the frozen audit prompt and keep the workflow verdict separate from the source-result classification.

- If `PASS`, route Step 0.7 exactly as its audit prompt requires. With any non-qualifying source result, mark it `COMPLETE`, keep Step 0.2 `GATED`, and create no successor/fix pair during the audit. In the audit report and final response, preserve the operator's explicit request for a later, separately frozen Chrome repeat and identify preparation of that new pair—not a live retry—as the requested follow-up planning action.
- If `FAIL`, mark Step 0.7 `FIX_REQUIRED` and create only the fix pair required by the frozen audit prompt. Include all audit findings and original regression criteria; do not perform the fix or a live Chrome run.
- If `BLOCKED`, record the exact blocker, grant no green flag, and do not create or run a Chrome cycle.

The later Chrome cycle, if validly prepared and authorized after audit routing, must use a new cycle identity, separate sanitized evidence/tooling/profile paths, fresh one-use invocation markers and budgets, installed Chrome explicitly, zero direct monetary cost, and the same no-secrets/no-bypass/no-retry protections. It must diagnose the login-page failure only through privacy-safe metadata and operator-visible browser behavior; it must not weaken POST controls merely to make the page work.

In the final response, lead with the audit verdict and exact source-result classification, link the audit report, report findings by severity, state Step 0.7 and Step 0.2 routing, and reconcile exact live evidence without rerunning it. Confirm zero audit network/browser/profile access, zero audit cost, no implementation or live retry, and the preserved operator request for a future Chrome-only repeat cycle.
