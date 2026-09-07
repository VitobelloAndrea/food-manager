# Food Manager — Implementation Roadmap

Status: pre-implementation plan  
Last reviewed: 2026-08-30  
Planning assumption: a small team of one to three engineers, with part-time product, design, data/legal, and nutrition expertise.

## Planning principles

1. **Data access is the first product gate.** Do not build the consumer application around an access method that cannot lawfully and reliably support it.
2. **Price scope is part of the value.** Retailer, channel, service area/store, promotion conditions, and observation time are mandatory fields, not metadata to add later.
3. **Exact identity and equivalence are different.** A 500 g package and a 1 kg package can be alternatives, but they are not the same trade item.
4. **Preserve evidence.** Store raw responses or hashes where permitted, parser version, source URL, context, and observation time so a normalized value can be audited.
5. **Start as a modular monolith.** Separate domain modules in code and tables; split processes or services only in response to measured operational needs.
6. **Use stage gates.** Each phase has a validation decision. A calendar date alone is not permission to proceed.
7. **Treat privacy and safety as product behavior.** Data minimization, provenance, deletion, and non-medical positioning are requirements, not a later hardening phase.

The duration ranges below are directional and assume that commercial outreach and legal review can run in parallel with technical research. Negotiating data rights can take longer than the engineering phases.

## Phase overview

| Phase | Indicative effort | Primary decision |
|---|---:|---|
| 0 — Feasibility research | 3–6 weeks | Is there a technically and commercially viable data path? |
| 1 — Data-ingestion prototype | 4–6 weeks | Can one or two connectors run correctly for several weeks? |
| 2 — Product normalization | 4–6 weeks | Can exact products be matched with acceptable precision? |
| 3 — Grocery browsing and tracking MVP | 8–12 weeks | Does transparent, limited coverage create repeat user value? |
| 4 — User nutrition profile | 4–6 weeks | Can profiles be useful, private, and safe without clinical claims? |
| 5 — Meal planning | 8–12 weeks | Can plans satisfy nutrition, budget, and purchasability constraints? |
| 6 — Recipe integration/generation | 6–10 weeks | Are recipes reproducible, nutritionally consistent, and actionable? |
| 7 — Training functionality | Separate future initiative | Does training materially improve the product and justify added risk? |

## Phase 0 — Grocery-data feasibility research

### Objective

Establish whether product, price, promotion, location, availability, and label data can be obtained with adequate technical reliability and commercial rights. The detailed baseline is in [GROCERY_DATA_FEASIBILITY.md](GROCERY_DATA_FEASIBILITY.md).

### Main components

- source register for every candidate retailer and provider;
- documented API/feed and partnership outreach to retailers, GS1 Italy, ShopFully, and commercial market-data providers;
- Terms of Service, robots, database-right, image, trademark, open-license, and redistribution review;
- ten-request-scale, read-only technical probes against public pages/endpoints only;
- selection of two postcodes/service areas and 100–200 representative packaged products;
- field-coverage matrix: name, brand, pack, GTIN, current/reference/unit price, promotion dates/conditions, availability, ingredients, nutrition, image, retailer SKU;
- test of how address, postcode, store, fulfillment service, authentication, and loyalty state change the response;
- preliminary product and price-observation schemas;
- provider cost/SLA questions and a basic unit-economics model.

### Dependencies

- access to retailer public services and current terms;
- legal counsel for Italian/EU database, contract, intellectual-property, consumer-price, and privacy questions;
- business contacts or data-vendor trials;
- a clear proposed use: internal research, consumer display, alerts, derived comparisons, or resale are not interchangeable.

### Technical and commercial risks

- confusing an undocumented endpoint with a supported API;
- testing a generic web price that changes after store selection;
- sample bias toward packaged goods with good metadata;
- providers offering analytics but not consumer-facing redistribution rights;
- legal negotiation taking longer than engineering.

### Expected output

- completed feasibility report and source matrix;
- reproducible request notes without an aggressive crawler;
- shortlist of two retailer sources and one product database;
- written list of access/redistribution questions sent to source owners;
- a go, conditional-go, pivot-to-licensed-data, or stop recommendation.

### Gate before proceeding

Proceed to Phase 1 only if public, trial, or explicitly permitted access can retrieve useful records in a narrowly defined context without bypassing access controls, and if at least one credible production-rights path has been identified. A POC may test a source while legal review is pending, but its data must remain internal and ephemeral.

## Phase 1 — Data-ingestion prototype

### Objective

Prove that one or two connectors can collect fresh, traceable observations repeatedly without building the consumer application.

### Main components

- a small connector interface: discover listings, fetch detail, fetch price/offer, select location context, and report health;
- per-source policy configuration: permitted routes, request rate, cache duration, concurrency, retention, and kill switch;
- scheduled jobs with retries, exponential backoff, idempotency, and bounded concurrency;
- raw-response storage only where permitted; otherwise retain hashes, selected evidence fields, HTTP metadata, and parser version;
- append-only listing/price observations in PostgreSQL;
- schema validation, data-quality checks, and change detection;
- operational dashboard for freshness, request success, field completeness, unexpected schema changes, and source load;
- manual verification set spanning ordinary, promotional, out-of-stock, multipack, and size-variant products.

### Dependencies

- Phase 0 source decision and policy register;
- stable pilot postcodes/stores/services;
- test fixtures obtained legitimately;
- a minimal deployment environment and PostgreSQL.

### Technical risks

- CAPTCHA/WAF challenge after store selection;
- sessions, cookies, CSRF/protection tokens, or service context expiring;
- hidden pagination caps and partial catalogs;
- frontend or internal API contract changes;
- false `available` values before a fulfillment location is selected;
- recording a reference price as the current price or missing member-only conditions.

### Expected output

- 200–1,000 current listings across one or two sources;
- at least 14 days, preferably 28 days, of scheduled observations;
- coverage and accuracy report by source and field;
- connector runbook, rate/load report, failure taxonomy, and estimated maintenance cost;
- no end-user accounts or public price publication.

### Gate before proceeding

- at least 95% scheduled-run success;
- less than 5% schema/parser failures;
- sampled price accuracy at least 98%;
- promotions preserve reference price, conditions, and validity dates when the source provides them;
- every observation carries channel/location and time context;
- failures do not trigger uncontrolled retries;
- legal/commercial review has not produced a stop signal.

If a connector requires evading access controls or changes every few days, replace the source or obtain a feed rather than normalizing around it.

## Phase 2 — Product normalization and matching

### Objective

Create a stable internal product catalog while keeping source listings, price observations, and equivalence relationships separate.

### Main components

- normalized quantity and packaging parser (`500 g`, `6 × 125 g`, `1 L`, variable weight);
- identifier table supporting GTIN-8/12/13/14, retailer SKU, source IDs, and confidence/provenance;
- canonical product/trade-item record with brand, name, category, package, label data, and lifecycle;
- retailer listing record and listing-to-product match;
- nutrition model with basis (`per 100 g`, `per 100 ml`, serving), units, nutrients, source, and observed/valid dates;
- deterministic exact-GTIN matching with checksum validation;
- conservative brand/name/quantity/category matching where GTIN is missing;
- explicit product-family/equivalence relationships for alternatives rather than identity merges;
- human review queue with merge/split audit history;
- enrichment from Open Food Facts or a licensed label provider without overwriting a more authoritative retailer/package source silently.

### Dependencies

- representative source data from Phase 1;
- product-data source license and attribution/share-alike analysis;
- category taxonomy and unit vocabulary;
- labeled match/non-match test set.

### Technical risks

- different pack sizes, multipacks, recipes, regional variants, and private-label items being merged;
- missing or erroneous GTINs;
- retailer identifiers being stable only within a cooperative or service;
- ingredient/nutrition changes over time while the marketing name stays constant;
- open-data license obligations contaminating a proprietary combined database if boundaries are not designed deliberately.

### Expected output

- versioned product/listing/offer/location/observation schema;
- matcher with confidence and reason codes;
- review tool for uncertain matches;
- quality report by matching method, retailer, category, and package type;
- documented provenance for every externally sourced field.

### Gate before proceeding

- at least 98% precision for automatically accepted exact/high-confidence matches;
- fewer than 1% false merges in the reviewed sample;
- different sizes and multipacks are never collapsed into the same trade item;
- unmatched products remain useful as source-specific listings;
- every field can be traced to its source and observation date;
- license review approves the chosen data-combination and attribution approach.

Recall may be low at first. It is safer to show two unmerged listings than one false comparison.

## Phase 3 — Grocery browsing and tracking MVP

### Objective

Validate whether a small, transparent product and price service solves a recurring shopping problem.

### Main components

- responsive web application and a small HTTP API;
- search, category browsing, product card, retailer listing, offer, and price-history views;
- explicit location/service selector and scope badge on every price;
- account, saved/followed products, and shopping lists;
- daily or threshold-based alerts with deduplication and unsubscribe controls;
- list-cost estimate with missing/stale-price indicators—never a false exact total;
- product-match/data-error reporting;
- basic admin operations, connector health, and provenance view;
- privacy notice, account export/deletion, retention rules, access controls, logging, and backups;
- user analytics limited to the events needed for product validation.

### Dependencies

- passing Phase 1 and 2 gates;
- commercially defensible data rights for public display and notifications;
- email/push provider and consent design;
- secure authentication implementation;
- support process for stale or wrong data.

### Technical risks

- stale data presented as current;
- alert storms when a parser changes or a reference price is mistaken for a discount;
- search quality with sparse categories and aliases;
- one retailer outage degrading the whole experience;
- location leakage between sessions or users;
- costs of refresh frequency and notifications exceeding early value.

### Expected output

- invite-only MVP in a defined geographic area;
- one or two reliable data integrations;
- saved products, watches, shopping lists, and transparent list estimate;
- measured activation, weekly return use, alert engagement, error reports, and trust feedback.

### Gate before proceeding

- users understand the difference between observed online/service prices and shelf prices;
- a meaningful share of pilot users returns weekly and uses saved products or lists;
- wrong/stale-price reports remain below an agreed threshold and are resolved quickly;
- connector maintenance and data/licensing cost fit a plausible revenue model;
- no critical privacy or security findings remain.

Do not broaden retailer coverage merely to improve a marketing number. Add a source only when it meets the same rights and quality bar.

## Phase 4 — User nutrition profile

### Objective

Add non-clinical nutrition targets and preferences without yet generating complete meal plans.

### Main components

- profile fields limited to what a feature actually uses: age band/date of birth if necessary, sex only where a calculation requires it, height, weight, activity level, targets, dietary preferences, exclusions, allergens, and household portions;
- explicit purpose and consent records, edit/export/delete, retention controls, and field-level access rules;
- validated calorie/macro calculation methods with displayed assumptions and user overrides;
- nutrition display based on source values and measurement basis;
- disclaimer and escalation boundaries for pregnancy, minors, eating disorders, medical conditions, and unsafe targets;
- professional nutrition/safety review.

### Dependencies

- reliable normalized nutrition data and provenance;
- GDPR analysis, data-protection impact assessment trigger review, privacy copy, and security threat model;
- clear non-medical product positioning.

### Technical and safety risks

- treating inferred health data as ordinary preference data;
- collecting fields before there is a user benefit;
- inconsistent label bases and portion conversions;
- offering unsafe targets or implying diagnosis/treatment;
- exposing sensitive profile information through analytics, logs, or support tools.

### Expected output

- privacy-preserving profile and target dashboard;
- nutrition summaries for products and lists;
- documented calculations and safety rules;
- no automated personalized meal prescription yet.

### Gate before proceeding

- privacy/legal and nutrition-professional review approve the workflow;
- calculations reproduce a curated test set;
- users understand estimates and can override or delete profile data;
- sensitive data is absent from telemetry and protected in storage and access paths.

## Phase 5 — Constraint-based meal planning

### Objective

Generate practical weekly plans that connect nutritional constraints, user preferences, budget, time, and purchasable grocery listings.

### Main components

- constraint model for calories/macros, meals/day, exclusions, dislikes, preparation time, portions, pantry, and budget;
- deterministic optimizer or rules engine before relying on a generative model;
- candidate meal/ingredient library with normalized quantities and nutrition;
- price-aware substitutions using comparable—not necessarily identical—products;
- shopping-list reconciliation, unit conversion, package rounding, leftovers, and pantry deductions;
- explanations for trade-offs and an easy regenerate/edit flow;
- offline evaluation suite for constraint satisfaction, nutrition tolerance, cost, diversity, and ingredient feasibility.

### Dependencies

- Phase 3 repeat value and Phase 4 safe profiles;
- sufficiently broad and fresh grocery coverage in the pilot area;
- recipe/meal ingredient data with appropriate licenses;
- reliable unit and yield conversions.

### Technical and product risks

- mathematically valid but impractical or repetitive plans;
- budget totals that omit missing prices or package rounding;
- unsafe handling of allergies and dietary constraints;
- optimization instability when products become unavailable;
- using price as a proxy for nutritional quality.

### Expected output

- editable weekly plan with transparent constraints;
- generated shopping list tied to actual listings where possible;
- uncertainty indicators for missing prices and nutrition;
- evaluation and pilot-user satisfaction report.

### Gate before proceeding

- all hard exclusions pass a curated safety test set;
- nutrition and budget constraints are met within displayed tolerances;
- a human can understand and modify every plan;
- package quantities, leftovers, missing data, and substitutions are handled honestly;
- users save time compared with manual planning.

## Phase 6 — Recipe integration and generation

### Objective

Turn planned meals into reproducible cooking instructions and safe, price-aware substitutions.

### Main components

- licensed recipe corpus or internally authored templates;
- ingredient-to-product mapping and edible-yield/portion conversions;
- structured ingredients, quantities, timings, equipment, steps, allergens, and nutrition;
- substitution rules constrained by function, allergens, diet, availability, package size, and cost;
- generated-text validation and versioning;
- user feedback and correction loop.

### Dependencies

- Phase 5 constraint engine;
- recipe-content and image rights;
- culinary and nutrition review;
- a structured rather than free-text-only recipe representation.

### Technical and safety risks

- hallucinated quantities, temperatures, timings, or allergen-safe claims;
- copyright or license problems in recipe text/images;
- double-counting nutrition or confusing raw and cooked weights;
- substitutions that are nutritionally or culinarily invalid.

### Expected output

- structured recipes linked to meal plans and shopping lists;
- validated substitution suggestions;
- clear distinction between sourced, templated, and generated content.

### Gate before proceeding

- curated recipes are reproducible and nutrition totals reconcile within tolerance;
- generated instructions pass automated rules and human spot checks;
- source and image rights are documented;
- unsafe substitutions are blocked by hard rules, not just model prompting.

## Phase 7 — Training functionality (optional future initiative)

### Objective

Test whether training planning or activity integration creates incremental value for an established nutrition-and-shopping product.

### Main components

- user research on logging, planning, recovery, and nutrition linkage;
- separate training domain and permissions;
- OAuth integrations with Garmin, Strava, or other platforms only under their current developer terms;
- conservative plan templates, history, progression rules, and safety messaging;
- account unlinking and imported-data deletion.

### Dependencies

- validated demand from the existing user base;
- current platform API access and commercial terms;
- sports/medical safety review and a more mature privacy program;
- clear decision whether the product is wellness software or enters a regulated use case.

### Technical and safety risks

- API approval, scopes, quotas, and policy changes;
- overtraining or injury from inappropriate recommendations;
- much larger volume of sensitive behavioral and biometric data;
- loss of product focus.

### Expected output

- separate discovery prototype or limited integration, not a rewrite of the grocery system;
- evidence that training data improves an existing user outcome.

### Gate before proceeding

Proceed only if user research demonstrates material value, platform access is sustainable, privacy/safety controls are approved, and the work does not compromise the grocery and meal-planning core.

Automated grocery purchasing remains a later experimental phase. It would require retailer checkout partnerships, customer-support and substitution flows, payment/security analysis, order reconciliation, and consumer-law work. It should not be implemented through browser automation against consumer accounts.

## Recommended initial architecture

```text
Retailer/provider connectors       Scheduled job runner
            \                         /
             -> raw/evidence observations
                         |
                validation + normalization
                         |
                  matching/review queue
                         |
               PostgreSQL product catalog
               listings + price history
                         |
                modular application API
                         |
              responsive web application
```

### Deployable shape

Use one repository and one modular backend application, with PostgreSQL as the system of record. Run ingestion as scheduled commands or a separate worker process from the same codebase. Add object storage only for raw payloads or evidence that the source agreement permits retaining. The web application may be served separately for frontend ergonomics, but it does not require a microservice boundary.

A practical early stack could be a typed Python or TypeScript backend, PostgreSQL, a simple web frontend, and a managed scheduler. The exact framework is less important than the data contract, provenance, and testability.

### Suggested modules

- `sources`: connector code, source policy, location/session handling, raw mapping;
- `ingestion`: schedules, idempotency, retries, run state, evidence, health metrics;
- `catalog`: product, brand, category, package, identifiers, label/nutrition data;
- `commerce`: retailer, channel, store/service area, listing, offer, price observation, availability;
- `matching`: normalization, rules, candidate generation, confidence, review history;
- `users`: authentication, saved products, watches, shopping lists, notification preferences;
- later `nutrition`, `meals`, `recipes`, and `training` modules with explicit dependencies.

### Data and job design

- Keep price history append-only; derive “current” from the newest valid observation.
- Use database uniqueness constraints/idempotency keys so retries do not duplicate observations.
- Store monetary values as decimal minor units plus currency, never floating point.
- Store a location scope even when its value is `national_published`, `online_generic`, or `unknown`.
- Separate an offer's validity interval from the time it was observed.
- Version parsers and matching decisions.
- Cache source responses and prefer incremental refreshes when the source supports them.
- Begin with database-backed scheduled jobs. Introduce a managed queue only when jobs need independent scaling, isolation, or retry behavior that the scheduler cannot provide.

### Why not microservices, streaming, Kubernetes, or several databases?

The prototype's bottleneck is source permission and data correctness, not request throughput. Microservices would add network contracts, deployments, distributed tracing, and failure modes before module boundaries are stable. Kafka-style streaming would not make a daily source more current. Kubernetes would add operational work without resolving connector fragility. PostgreSQL supports transactional catalog data, JSON evidence metadata, relational matching, and early search well enough.

Split components later only when evidence supports it—for example, a connector with a conflicting runtime, a high-volume ingestion workload that affects user traffic, or search requirements that exceed PostgreSQL. Preserve modular interfaces now so that such a split is possible, but do not pay the operational cost in advance.

## Cross-phase workstreams

### Data governance and rights

Maintain a machine-readable source registry with owner, URLs, access classification, allowed fields, purposes, attribution, retention, display/redistribution rights, geographic scope, rate limits, review date, and kill switch. Re-review terms before every public launch and material use change.

### Quality and observability

Track request success, latency, response shape, field completeness, GTIN validity, price outliers, promotion consistency, listing churn, source freshness, match acceptance, manual corrections, and alert errors. A green HTTP status is not a data-quality success.

### Security and privacy

Threat-model authenticated surfaces, minimize profile data, encrypt in transit and at rest, use least privilege, separate production access, protect secrets, audit administrative actions, test backup restoration, and implement deletion/export. Do not place profile attributes in logs or third-party analytics.

### Commercial validation

Run provider/retailer outreach, license-cost modeling, user interviews, and willingness-to-pay experiments alongside engineering. Recalculate economics for daily refresh, geographic expansion, notifications, and data-provider minimums before adding each retailer.

## First 90-day decision path

1. **Weeks 1–3:** finalize source/legal register; contact Carrefour/Coop and commercial alternatives; define two locations and product sample.
2. **Weeks 2–6:** run the internal Carrefour + CoopShop + Open Food Facts experiment described in the feasibility report; collect no more than necessary and respect published controls.
3. **Weeks 5–8:** measure location scoping, GTIN coverage, price/promotion accuracy, nutrition enrichment, and connector maintenance; build the conservative matcher.
4. **Weeks 8–10:** obtain a legal/commercial opinion and compare direct, licensed-provider, and partnership costs.
5. **Weeks 10–12:** make the gate decision:
   - proceed with a source that has a defensible production path;
   - pivot to licensed feeds/retailer partnerships;
   - narrow the product to flyer/offers or user-contributed prices;
   - or stop before investing in consumer features.

The correct Phase 0 outcome may be “do not build the planned aggregator with these sources.” That is a successful feasibility result if it avoids building the wrong application.
