---
artifact: chat_start_prompt
framework_version: "1.0"
audit_id: "GOV-01"
status: "READY"
created_on: "2026-09-04"
governance_audit_prompt: "docs/audit/00-00-01-implementation-plan-and-workflow-audit.md"
expected_report: "docs/audit/00-00-01-implementation-plan-and-workflow-audit-report.md"
---

# Starting prompt — Food Manager governance audit

Work as the independent governance auditor for the Food Manager repository at:

`C:\Users\andrea.vitobello\food-manager`

Execute only governance audit **GOV-01**.

Before doing anything, read these files completely:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_STATUS.md`
4. `IMPLEMENTATION_PLAN.md`
5. `docs/audit/00-00-01-implementation-plan-and-workflow-audit.md`

Then read every additional file required by that audit prompt and perform all of its checks independently. Treat previous validation statements as untrusted claims and verify the actual files, paths, hashes, requirements, state transitions, and roadmap consistency yourself.

Hard boundaries:

- Do not implement Step 0.1 or any application/source code.
- Do not fix or rewrite the plan, workflow, templates, status content, or Esselunga prompt pair while auditing.
- Do not browse the internet or make requests to Esselunga or any other external service.
- Do not create accounts, incur cost, initialize Git, commit, deploy, or contact third parties.
- The only permitted writes are the required governance audit report and the final current-state transition in `IMPLEMENTATION_STATUS.md`.
- Return `PASS`, `FAIL`, or `BLOCKED` exactly according to the governance audit prompt. Do not soften a failing criterion into a recommendation.

The governance audit prompt must currently hash to:

`188FF9C19ED432554E900F8E8610F078570ED05816F330E03EAF776102BF9E8E`

Write the audit report to:

`docs/audit/00-00-01-implementation-plan-and-workflow-audit-report.md`

Route the verdict exactly as specified in the audit prompt. If `PASS`, release the existing Step 0.1 implementation hold without changing its frozen prompt pair. If `FAIL` or `BLOCKED`, keep Step 0.1 held and do not repair the findings.

In your final response, lead with the verdict, link the audit report, state whether Step 0.1 is authorized or still held, summarize findings by severity, and confirm zero network requests, EUR 0 cost, no implementation, and no edits to audited artifacts.

