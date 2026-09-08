---
artifact: chat_start_prompt
framework_version: "1.0"
workflow: "WORKFLOW.md"
step_id: "0.1"
step_name: "Esselunga public online-data feasibility spike"
cycle: "post-audit operator decision"
status: "DECISION_REQUIRED"
created_on: "2026-09-08"
audit_report: "docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md"
implementation_summary: "docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md"
research_report: "docs/research/00-01-esselunga-online-data-spike.md"
blocks: "Step 0.2 Carrefour online-data spike"
---

# Starting prompt — Step 0.1 closed; operator decision on mandatory Esselunga

Work as the workflow agent for the Food Manager repository at:

`C:\Users\andrea.vitobello\food-manager`

Step 0.1 is `COMPLETE`. Its independent fix audit returned `PASS` with source result `NOT_FEASIBLE`. Your task is to **obtain and record an explicit operator decision on mandatory Esselunga**, then create only the artifacts that decision authorizes.

Do not implement Step 0.2, do not create any prompt pair before the decision is made, do not run a live probe, and do not remove Esselunga from scope on your own judgement.

## Start here

Read completely before doing anything substantive:

1. `AGENTS.md`
2. `WORKFLOW.md`
3. `IMPLEMENTATION_PLAN.md`
4. `IMPLEMENTATION_STATUS.md`
5. [docs/audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md](../audit/00-01-02-esselunga-online-data-spike-fix-01-audit-report.md) — the audit that closed Step 0.1
6. [docs/summary/00-01-02-esselunga-online-data-spike-fix-01.md](../summary/00-01-02-esselunga-online-data-spike-fix-01.md)
7. [docs/research/00-01-esselunga-online-data-spike.md](../research/00-01-esselunga-online-data-spike.md), including the dated `2026-09-08` fix-cycle correction

Confirm `IMPLEMENTATION_STATUS.md` says Step 0.1 is `COMPLETE` with the green flag granted, Step 0.2 is `GATED`, and an explicit operator decision is the next authorized action. If the status says anything else, stop and report the conflict.

## Frozen hashes

Recompute and require these exact SHA-256 values before relying on any conclusion below:

| Artifact | Required SHA-256 |
|---|---|
| Step 0.1 implementation prompt | `4EF84F9DF1CC2DE5467AB7E63ED41CD25183BA42406AFF4805ED429F0C549EC7` |
| Step 0.1 audit prompt | `720DD63FE29C2C24D13BC339A724A19B51E2C283B88B13FB71071E3D2B8A0D0D` |
| Fix implementation prompt | `EBAED95C2E1AD0B0ED2B907AD884F44B21C6773BDA77403310FFC61A632306C3` |
| Fix audit prompt | `0704379DF9FCA78A2A9EE74C56BBF040D3C05C505F1A15797E5789270D194B70` |
| Fix audit report | `C3ED7376D33AF1A55CDA64E65264A0A3D10023907C7E0EAF11B15EF9C7350414` |
| Fix implementation summary | `AC431F4E3DD6AD55E8B4283FED0FB99FFFD3C759E76CE7D0A7383FD3277DF5F0` |

An unexplained mismatch is blocking. Never edit an artifact to make a hash match.

## What the audited evidence actually established

State this accurately to the operator; do not soften it and do not overstate it.

**Proven negative, within a method carried to the edge of its budget.** One manually gated invocation used exactly 25 of 25 authorized GET requests, fetched `robots.txt` first, and terminated on `request_budget_exhausted`. It retrieved the first-party application bundle `/ng-app/shell.min.js` (1,843,392 B) and 14 distinct product URLs. All 14 product pages returned one byte-identical 6,962 B AngularJS client shell containing **zero** occurrences of `prezzo`, `price`, `€`, or `itemprop`. Zero valid EUR prices were parsed, so `scope_type` is `not_applicable`. No 401/403/429, CAPTCHA, protected redirect, or robots disallow occurred.

**What was never tested.** The retained bundle shows prices are fetched client-side by XHR, not server-rendered. Two contract families were identified **after** the request budget was already spent:

- `getProductDetail(code)` → **`GET /commerce/resources/displayable/detail/code/<code>`** — a plain GET in the public `displayable` namespace, taking a product code. The product sitemap supplies 17,860 distinct codes. **This path was never requested.**
- `findProductSet(...)` → `POST /commerce/resources/displayable/productset`, plus `/commerce/resources/search/facet` — POST was outside the GET/HEAD-only budget.

**Robots status of the untested path.** The captured 472-byte `robots.txt` has a single `*` group whose disallow list is `*/drive/*`, `*/ordini/*`, `*/ordini-precedenti/*`, `*/account/*`, `*/area-utenti/*`, `*/ricerca/*`, `*/auth/*`, `*/ordini-precedenti.html`, `*state=*`, `*freevisit=*`, `*freeVisit=*`, `*/nav/supermercato/visit*`, `*/nav/drive/visit*`, `*/nav/prenotazioni/visit*`, `/*.pdf$`. It does **not** disallow `/commerce/resources/displayable/`. Note the alignment: `*/auth/*` covers exactly the 107 authenticated route literals in the bundle, while the `displayable` namespace sits on the public side of that line.

**This does not amount to permission.** Robots `Allow` is not consent, official support, stability, or a reuse right. `NOT_FEASIBLE` correctly describes the responses actually observed. It is *not* a proof that no public price is obtainable, and the audit says so explicitly.

## The decision

Esselunga is mandatory under `IMPLEMENTATION_PLAN.md` and `AGENTS.md`; a negative result cannot silently end it. Put these options to the operator and record the answer verbatim. Do not choose on their behalf, and do not present a recommendation as a decision already taken.

| Option | What it means | What it unlocks | Cost/risk |
|---|---|---|---|
| **A — One more bounded Esselunga experiment** | Authorize a new, small, manually gated GET-only probe against `/commerce/resources/displayable/detail/code/<code>` for a handful of sitemap codes, robots re-fetched first, same stop conditions | Resolves the one material open question before Esselunga is judged | EUR 0; a new frozen prompt pair and a new plan step are required first |
| **B — Accept the negative result** | Treat Esselunga as not viable on the permitted public surface and invoke the operator's existing three-retailer fallback (Esselunga dropped, Carrefour + Unes + Pam, or the trimmed set) | Step 0.2 Carrefour becomes `READY` | Drops the mandatory retailer on evidence that has a known, disclosed gap |
| **C — Proceed with Esselunga unresolved** | Move to Step 0.2 while explicitly recording Esselunga as unresolved rather than infeasible | Step 0.2 Carrefour becomes `READY` | Carries an open question into Phase 1 connector decisions at Step 0.5 |

## What you may create, per outcome

Create nothing until the operator answers.

**If A:** Esselunga's follow-up work is a **new step**, not a fix cycle — Step 0.1 passed its audit and must not be reopened. Adding it therefore requires a governed edit to `IMPLEMENTATION_PLAN.md` plus a new prompt pair from the current templates. Agree the step ID and slug with the operator rather than inventing one; do not reuse the `00-01-03` fix-02 slot, which belongs to a fix cycle that does not exist. The new prompt must preserve every original constraint: one gated invocation, an explicit small request ceiling, GET/HEAD only, robots first and honoured as captured at that time, sequential with a minimum two-second interval, immediate no-retry stop on 401/403/429/CAPTCHA/protected redirect/disallow, a new gitignored `.local/` evidence root, EUR 0, and no account, address, postcode, store selection, or POST. Carry forward audit findings `A-008` (robots agent-prefix threshold) and `A-009` (state the extraction expression for any literal counts). Mark it `READY`; do not implement it.

**If B or C:** create both `docs/prompt/00-02-01-carrefour-online-data-spike.md` and `docs/audit/00-02-01-carrefour-online-data-spike-audit.md` from the current templates, consistent with Step 0.2 in `IMPLEMENTATION_PLAN.md`, and mark Step 0.2 `READY`. Carry forward the corrected robots matcher, the discovery-ordering lesson, the mandatory requests-used-versus-authorized and termination-condition disclosure, and findings `A-008`/`A-009` as explicit requirements. Do not implement Step 0.2. Under B, record the retailer-scope change explicitly in `IMPLEMENTATION_STATUS.md` and `IMPLEMENTATION_PLAN.md`; Esselunga must not simply disappear from the tables.

In every case, update `IMPLEMENTATION_STATUS.md` as a **current snapshot only**: record the decision, its date, the resulting state, and the next authorized action. The decision itself belongs in the status file and, where it changes scope, in `IMPLEMENTATION_PLAN.md` — not buried in a chat transcript.

## Hard limits for this chat

- No live HTTP request to any retailer under any option. A new probe needs a new frozen prompt first.
- No Step 0.2 implementation, no application scaffolding, no other retailer code.
- No edit to any frozen prompt, finalized summary, audit report, or `.local/esselunga-step-00-01-0{1,2}/` evidence. Corrections are dated addenda.
- No commit, push, repository initialization, deployment, publication, retailer contact, account creation, or terms acceptance.
- Direct monetary spend stays EUR 0.
- Do not describe Esselunga as approved, official, supported, stable, complete, or commercially reusable.

## Final response

State the operator's recorded decision, the artifacts you created as a direct consequence, the resulting workflow state, and the single next authorized action. Distinguish plainly between "no public price was observed on the surface actually sampled" and "no public price exists".
