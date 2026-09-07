# Audit artifacts

Create each audit prompt at the same time as its implementation prompt using `AUDIT_PROMPT_TEMPLATE.md`. After implementation reaches `AUDIT_PENDING`, an independent audit role creates the corresponding `-audit-report.md` from `AUDIT_REPORT_TEMPLATE.md`.

The auditor verifies the actual work and treats the summary as claims. It does not fix defects. `PASS` is the only green flag; `FAIL` creates a fix prompt/audit pair; `BLOCKED` records missing evidence or external state.

