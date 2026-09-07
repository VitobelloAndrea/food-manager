# Repository instructions for coding and audit agents

All work in this repository must follow [WORKFLOW.md](WORKFLOW.md).

## Before implementation or audit

1. Read this file, `WORKFLOW.md`, `IMPLEMENTATION_PLAN.md`, `IMPLEMENTATION_STATUS.md`, and the active artifact completely.
2. Read the paired implementation/audit prompt and every project source listed by it.
3. Inspect the worktree and preserve unrelated user changes.
4. Confirm the artifact pair exists, IDs/paths match, and status authorizes the requested role.
5. If state or artifacts conflict, stop and report the conflict rather than inventing a transition.

## Implementation role

- Work only within the frozen implementation prompt.
- Move `READY` to `IN_PROGRESS` before substantive work.
- Read the paired audit prompt so required evidence is produced, but do not perform or pre-judge the formal audit.
- Use the templates and exact cross-links; replace every placeholder in instantiated artifacts.
- Record exact verification, warnings, failures, retries, external requests, data scope, and cost.
- Create the implementation summary and move status to `AUDIT_PENDING`.
- Never mark your own implementation `COMPLETE`, grant a green flag, write the audit report, or create successor prompts.

## Audit role

- Prefer a fresh chat/agent independent of implementation.
- Treat summaries as claims; inspect source, tests, evidence, current state, and relevant primary external sources.
- Do not fix defects during the audit.
- Write a separate audit report with `PASS`, `FAIL`, or `BLOCKED`.
- Route the verdict exactly as `WORKFLOW.md` and the audit prompt require.
- Only audit `PASS` may mark a step `COMPLETE`; a negative source experiment can still be methodologically complete while blocking its successor.

## Standing project constraints

- Direct monetary spend is EUR 0 unless the user explicitly authorizes otherwise.
- Retailer order: Esselunga, Carrefour, Unes, Pam; Lidl and others are Wave 2.
- Esselunga is mandatory; Pam is the only currently authorized fallback omission.
- Online and area/service prices are acceptable; physical-store-specific coverage is not required.
- Never bypass access controls, use proxy/CAPTCHA services, automate retailer accounts, or reverse-engineer private mobile APIs.
- Default tests are offline. Live probes must be manually gated, bounded, sequential, cache-aware, and stop on denial/challenge.
- Every price must retain scope, source, freshness, and observation time; availability is not shelf stock.
- Keep product identity, retailer listing, and price/offer observation separate.
- Preserve unrelated worktree changes. Do not initialize Git, commit, publish, deploy, contact third parties, create accounts, or accept terms without explicit authorization.
- Keep credentials, cookies, tokens, personal addresses, and customer data out of source, fixtures, logs, prompts, summaries, and audit artifacts.

