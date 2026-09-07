# Implementation and audit workflow

This repository uses a prompt-first, evidence-first workflow. A task is not complete when its implementation finishes; it is complete only after a separate audit returns `PASS`. [IMPLEMENTATION_STATUS.md](IMPLEMENTATION_STATUS.md) is the current-state dashboard, not a history or completion report.

All implementation prompts, implementation summaries, audit prompts, and audit reports must follow this workflow and the current templates. The rules apply to code, data experiments, documentation steps, source probes, fixes, refactors, migrations, and release work.

## Required artifact set

Every implementation cycle has three predeclared paths and one later audit output:

1. `docs/prompt/<PP>-<SS>-<CC>-<slug>.md` — frozen implementation instructions.
2. `docs/audit/<PP>-<SS>-<CC>-<slug>-audit.md` — frozen audit instructions, created with the implementation prompt before work begins.
3. `docs/summary/<PP>-<SS>-<CC>-<slug>.md` — implementation evidence and handoff, created after implementation finishes.
4. `docs/audit/<PP>-<SS>-<CC>-<slug>-audit-report.md` — independent audit evidence and verdict.

Templates and folder `README.md` files keep descriptive names. Every instantiated cycle artifact uses a zero-padded numeric prefix:

- `PP` — two-digit phase (`00` for feasibility closure, `01` for ingestion prototype);
- `SS` — two-digit step within the phase;
- `CC` — two-digit cycle (`01` initial implementation, `02` first fix, and so on);
- `slug` — lower-case kebab-case description.

Example initial cycle:

```text
docs/prompt/01-04-01-esselunga-production-connector.md
docs/summary/01-04-01-esselunga-production-connector.md
docs/audit/01-04-01-esselunga-production-connector-audit.md
docs/audit/01-04-01-esselunga-production-connector-audit-report.md
```

Example first fix cycle:

```text
docs/prompt/01-04-02-esselunga-production-connector-fix-01.md
docs/summary/01-04-02-esselunga-production-connector-fix-01.md
docs/audit/01-04-02-esselunga-production-connector-fix-01-audit.md
docs/audit/01-04-02-esselunga-production-connector-fix-01-audit-report.md
```

## State machine

```text
PLANNED
  -> GATED                predecessor or operator decision is outstanding
  -> READY                implementation prompt + paired audit prompt exist
  -> IN_PROGRESS          implementation has started; pair is frozen
  -> AUDIT_PENDING        implementation summary exists
  -> AUDIT_IN_PROGRESS    independent audit has started
      -> COMPLETE         audit report verdict is PASS; green flag granted
      -> FIX_REQUIRED     audit report verdict is FAIL; fix pair required
      -> BLOCKED          no defensible verdict or required decision/evidence absent

FIX_REQUIRED -> READY -> IN_PROGRESS -> AUDIT_PENDING -> AUDIT_IN_PROGRESS -> ...
```

Only an audit report with verdict `PASS` may move a step to `COMPLETE`. Passing implementation tests is necessary evidence but is not a green flag. The implementation role stops at `AUDIT_PENDING`.

An experiment may produce a negative domain result and still receive an audit `PASS` when the method, evidence, and conclusions satisfy the frozen prompt. In that case the step is complete, but its successor may remain `GATED` or `BLOCKED`. Audit verdict and business/source feasibility conclusion are separate fields.

## Phase 1 — Prepare a task

Before implementation:

1. Confirm the next step in [IMPLEMENTATION_PLAN.md](IMPLEMENTATION_PLAN.md).
2. Define the step ID, objective, decision context, scope, non-goals, constraints, stable requirement IDs, binary acceptance criteria, mandatory checks, expected external actions, request/cost budgets, and artifact paths.
3. Create the implementation prompt from `docs/prompt/IMPLEMENTATION_PROMPT_TEMPLATE.md`.
4. Create the paired audit prompt from `docs/audit/AUDIT_PROMPT_TEMPLATE.md`. It must check every implementation requirement and acceptance-criterion ID independently.
5. Update `IMPLEMENTATION_STATUS.md` to `READY` and link the pair.
6. Verify there is no conflicting active cycle.
7. When implementation begins, record or be able to reproduce SHA-256 hashes of both prompts. The pair is frozen from that point.

If the repository is not yet under version control, record that fact. Do not initialize a repository or create a commit unless the user explicitly authorizes it. Lack of Git does not relax artifact immutability: changed requirements need a replacement cycle, not a silent edit.

## Phase 2 — Implement and hand off

The implementation role:

1. Reads `AGENTS.md`, this workflow, `IMPLEMENTATION_STATUS.md`, the active implementation prompt, its paired audit prompt, and every required source completely.
2. Confirms status is `READY`, then changes it to `IN_PROGRESS` before substantive work.
3. Inspects the worktree and preserves unrelated user changes.
4. Implements only the authorized scope and maintains every listed invariant.
5. Runs the prompt's exact verification commands and records results, warnings, failed attempts, retries, skips, hashes, request counts, source context, external actions, and cost.
6. Creates the declared summary from `docs/summary/IMPLEMENTATION_SUMMARY_TEMPLATE.md`.
7. Updates only current fields in `IMPLEMENTATION_STATUS.md`: set `AUDIT_PENDING`, link prompt/summary/audit prompt, and name the independent audit as the next action.
8. Stops.

The implementation role must not:

- declare the step `COMPLETE` or grant a green flag;
- perform its own formal audit or write the audit report;
- create successor or fix prompts;
- hide failed checks, challenges, incomplete fields, source uncertainty, network requests, or cost;
- silently rewrite a frozen prompt, finalized summary, or earlier evidence.

Finalized summaries are evidence records. Corrections are dated addenda or new fix-cycle summaries.

## Phase 3 — Audit independently

Use a fresh chat or independent agent where practical. The auditor:

1. changes status from `AUDIT_PENDING` to `AUDIT_IN_PROGRESS`;
2. follows the pre-created audit prompt but treats the implementation summary as untrusted claims;
3. inspects actual code, tests, configuration, data/evidence metadata, status changes, and worktree boundaries;
4. reruns verification and creates its own hostile/boundary checks within the source, request, privacy, and cost policy;
5. does not repair implementation defects;
6. writes the audit report from `docs/audit/AUDIT_REPORT_TEMPLATE.md` with `PASS`, `FAIL`, or `BLOCKED`.

Verdicts:

- `PASS`: every acceptance criterion is supported, no blocking or major defect remains, and residual risks fit the step scope.
- `FAIL`: a requirement or acceptance criterion fails, evidence is contradicted, or a material undisclosed defect exists.
- `BLOCKED`: required evidence or external state prevents a defensible pass/fail verdict.

Source experiments also record a separate result classification such as `CONNECTOR_CANDIDATE`, `PARTIAL_PUBLIC_ONLY`, `BLOCKED_BY_CONTEXT`, or `NOT_FEASIBLE`. A `PASS` audit never upgrades that classification.

## Phase 4 — Route the verdict

For `PASS`:

1. record the green flag and audit-report link in `IMPLEMENTATION_STATUS.md`;
2. mark the audited step `COMPLETE`;
3. evaluate the successor gate in `IMPLEMENTATION_PLAN.md` and the audit prompt;
4. if the gate passes, create both successor prompts from the current templates and mark it `READY`;
5. if the gate does not pass, mark the successor `GATED` or `BLOCKED`, record the exact reason and next operator decision, and create no implementation pair;
6. do not implement the successor.

For `FAIL`:

1. mark the step `FIX_REQUIRED` and link the report;
2. create the next numbered fix implementation prompt covering every blocking/major finding;
3. create its paired fix audit prompt at the same time;
4. require the fix audit to recheck the original criteria, every failed finding, and regression risks;
5. mark the fix cycle `READY`; do not implement it during the audit.

For `BLOCKED`, record the exact missing evidence, access state, or external dependency. Do not grant a green flag or manufacture a successor.

## Status-document boundary

`IMPLEMENTATION_STATUS.md` contains only:

- current overall stage and active step;
- current state and green flag, if any;
- active artifact links and frozen hashes when available;
- current retailer/source result classifications;
- active blockers/risks;
- current cost and external-action totals;
- next authorized action;
- immediate planning estimates.

Detailed file lists, command transcripts, payload hashes, request logs, design rationale, and completion narratives belong in implementation summaries and audit reports.

## Project-specific source rules

All source experiments and connectors must follow these rules unless the user explicitly changes them in a future prompt:

- Direct monetary cost is EUR 0.
- Use public, read-only access only; do not create retailer accounts or automate customer sessions.
- Do not bypass CAPTCHA, WAF, authentication, robots restrictions, rate limits, CSRF/protection controls, or location gates.
- Do not use proxy rotation, residential proxy services, CAPTCHA solvers, leaked/private keys, mobile-app reverse engineering, or identity evasion.
- A 401, 403, 429, CAPTCHA, explicit denial, or abnormal response is a stop condition, not a retry target.
- Live checks are off by default, sequential, cache-aware, explicitly budgeted, and manually invoked.
- The default tests are deterministic and network-free.
- Record source URL/endpoint class, context/scope, UTC observation time, request count, response status/content type, parser version, and evidence hash where permitted.
- Never claim that reachability equals official support, permission, commercial reuse rights, physical-store price, or real-time stock.
- Raw payloads remain local and gitignored unless a prompt explicitly approves a minimized fixture after rights/privacy review.
- Never store secrets, session cookies, tokens, precise user addresses, or personal retailer-account data in artifacts.
- Stop and report rather than widening the means of access.

## Project-specific product rules

- MVP retailer order is Esselunga, Carrefour, Unes, Pam. Lidl is Wave 2.
- Esselunga is mandatory. A negative Esselunga feasibility result requires an operator decision; it cannot be silently dropped.
- Pam may be deferred only under the user's explicit three-retailer fallback.
- Online prices are acceptable; physical-store-specific prices are not required.
- All displayed prices require retailer, online/area scope, observation time, source, and freshness.
- Product and retailer listing are separate entities; price history is append-only.
- GTIN is useful but optional; false merges are worse than unmatched listings.
- Nutrition, meal plans, recipes, training, and purchasing cannot enter an earlier prompt merely because the architecture could support them.

## Template conformance

Instantiated artifacts must:

- retain YAML frontmatter and replace every `{{PLACEHOLDER}}`;
- link to the paired artifacts using repository-relative paths;
- use the same step name, step ID, cycle, requirement IDs, acceptance IDs, and output paths across the pair and summary/report;
- include explicit cost, credential, network, privacy, and external-mutation reporting;
- define exact commands when a project toolchain exists, or bounded environment-discovery commands when it does not;
- distinguish implementation evidence from independent audit evidence;
- contain no unsupported `PASS`, completion, legality, or data-quality claim.

## No automatic commits or publication

No role may initialize Git, create a commit, push, open a pull request, deploy, publish data, contact a retailer, accept terms, create an external account, or incur cost unless the active prompt and user authorization explicitly permit that action.

