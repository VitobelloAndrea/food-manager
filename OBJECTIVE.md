# Food Manager — Product Objective

Status: product definition for feasibility validation  
Last reviewed: 2026-08-30

## Problem statement

Planning affordable, nutritionally appropriate meals is fragmented work. A person must move between retailer sites, flyers, nutrition labels, recipe tools, notes, and shopping-list applications. Prices and promotions often depend on a postcode, store, fulfillment service, loyalty program, or date. Product descriptions differ between retailers, which makes meaningful comparison difficult. The user is left to answer three connected questions manually:

1. What should I eat?
2. What do I need to buy?
3. Where and when can I buy it at an acceptable price?

The hardest prerequisite is not meal-plan generation. It is obtaining lawful, sufficiently complete, fresh, and correctly scoped grocery data. A technically reachable web endpoint is not automatically a supported or commercially reusable data source.

## Product vision

Food Manager should become a trusted bridge between grocery shopping and personal nutrition. It should represent the same packaged product consistently across retailers, attach time- and location-specific offers to that product, and turn a user's preferences and objectives into practical shopping decisions.

The long-term experience is:

- understand a user's dietary preferences, constraints, budget, and household needs;
- show products and comparable alternatives with transparent price, promotion, location, and freshness context;
- maintain shopping lists and price watches;
- build meal plans and recipes that can be bought in the user's real grocery market;
- optionally incorporate training goals later;
- never imply that an observed online price is a national shelf price or that online availability is physical-store stock.

Food Manager is a decision-support product, not initially a retailer, medical device, dietetic service, or automated purchasing agent.

## Target users

The initial target is an Italy-based, price-conscious grocery shopper who:

- buys packaged groceries from more than one supermarket;
- plans at least some purchases in advance;
- is willing to select a postcode, online fulfillment area, or store;
- wants to save products, monitor price changes, and maintain shopping lists;
- values simple nutrition-label information but does not require clinical advice.

Useful early-user segments include students and young professionals, households managing a weekly budget, fitness-oriented users tracking calories or macros, and people coordinating recurring household purchases.

The first prototype should recruit users in one or two deliberately chosen service areas. It should not claim national coverage.

## Core value proposition

> One place to identify the grocery product, understand the price actually observed for a defined retailer/location/channel, save or compare it, and turn it into an actionable shopping list.

The differentiator is the connection between normalized product identity and explicitly scoped commercial observations. A price without its retailer, service area or store, channel, observation time, promotion conditions, and source confidence is not dependable enough for the product.

## Capability horizons

### MVP: grocery browsing and tracking

The MVP is intentionally narrow:

- one Italian pilot area, with one or two retailer integrations approved for prototype use;
- packaged products, not a promise of the complete fresh or variable-weight assortment;
- normalized product cards with source provenance and match confidence;
- retailer listings and current observed prices, unit prices, promotions, and availability when the source exposes them;
- unambiguous labeling of price scope: online service, selected fulfillment store, selected physical store, leaflet area, or national published offer;
- price observations and simple price history;
- search and category browsing;
- saved/followed products and threshold or promotion alerts;
- shopping lists with a current observed-cost estimate and freshness warning;
- an internal review workflow for uncertain product matches and data-quality problems.

An MVP integration is not production-ready merely because its parser works. Before public launch, the business must establish a lawful and commercially sustainable access path for every published source.

### Medium-term capabilities

These should begin only after the grocery-data foundation meets its quality and rights gates:

- broader retailer and geographic coverage;
- product equivalence and substitution suggestions, separate from exact identity matching;
- household pantry and recurring-purchase support;
- user nutrition profiles, dietary preferences, allergies, exclusions, calorie and macro targets;
- budget-aware meal planning connected to available products and shopping lists;
- recipe generation or licensed recipe retrieval, nutrition calculation, and substitutions;
- higher-quality alerts, recommendations, and shopping-cost estimates;
- retailer or affiliate deep links where a valid commercial program exists.

### Long-term or experimental capabilities

- training-plan generation and training-history management;
- Garmin, Strava, or other fitness-platform integrations;
- demand or price forecasting;
- semi-automated baskets and retailer checkout handoff;
- automated grocery purchasing;
- personalized health or performance recommendations that could enter regulated or clinical territory.

These capabilities must not shape the initial deployment architecture beyond preserving clean domain boundaries and user consent records.

## Explicitly excluded from the MVP

- comprehensive coverage of every Italian supermarket, store, and SKU;
- guaranteed real-time physical shelf stock;
- meal-plan or recipe generation;
- calorie/macro prescriptions or medical nutrition advice;
- allergy-safety guarantees based on normalized data;
- training plans or fitness integrations;
- automated purchasing, payment handling, or retailer account automation;
- AI recommendations, demand forecasts, or future-price predictions;
- receipt OCR, pantry computer vision, and barcode-scanning applications;
- scraping authenticated mobile-app APIs, bypassing CAPTCHA/WAF controls, or evading rate limits;
- microservices, event streaming, Kubernetes, or a multi-database platform.

## Possible monetization directions

These are hypotheses to validate, not assumptions embedded in the MVP:

- consumer subscription for advanced alerts, price history, household planning, and meal/budget optimization;
- retailer, brand, or delivery-platform affiliate revenue with prominent disclosure and no ranking distortion;
- sponsored placements that are visually separated from organic comparison results;
- a premium nutrition/fitness tier, only after privacy, safety, and professional-review requirements are understood;
- anonymized, aggregate market insight only where source licenses and privacy rules explicitly permit it;
- B2B catalog-normalization or shopping-intelligence services based on data the company is entitled to reuse.

Advertising or affiliate economics must never be used to justify collecting or redistributing retailer data without permission. Selling raw retailer price history is a distinct licensing question from showing a price to a consumer.

## Major assumptions to test

1. At least one retailer, aggregator, or data vendor will permit a commercially viable price/catalog integration at an affordable early-stage cost.
2. A narrowly scoped online or fulfillment-store price is useful to users even when it is not the physical shelf price.
3. Retailer context can be selected reproducibly by postcode, address, service, or store without simulating checkout or using customer credentials.
4. Product data can be refreshed at least daily without unreasonable source load or operational cost.
5. GTIN/EAN is present often enough to anchor exact matching for packaged goods; other matches can be held for review.
6. Open Food Facts or a commercial label source can fill nutrition/ingredient gaps without obscuring provenance or violating license terms.
7. Users will accept incomplete retailer coverage if price scope and freshness are honest.
8. A small team can maintain the first connectors while partnership discussions continue.
9. Notifications and shopping lists create repeat value before meal planning exists.

## Major risks

### Data and commercial risk

- Retailers do not offer supported public catalog/price APIs, and accessible web APIs can change without notice.
- Terms of Service, EU database rights, image rights, trademarks, and source-specific licenses can prevent extraction or commercial redistribution.
- A third-party scraper does not transfer the retailer's permission to reuse data.
- Store, postcode, delivery, click-and-collect, loyalty, and app-only contexts produce different prices and promotions.
- National chains such as Coop, Conad, and Despar are operationally fragmented; one connector does not imply group-wide coverage.
- A price-only product has weak defensibility if licensed access, normalization quality, and user workflow do not improve together.

### Technical and product risk

- GTIN is missing, incorrect, or not exposed; different pack sizes and multipacks are falsely merged.
- Bot protection, session state, dynamic tokens, and frontend changes make connectors unreliable.
- Availability usually represents an online fulfillment channel, not physical shelf inventory.
- Promotion conditions—loyalty card, multibuy, quantity limit, member coupon, or service—are lost during normalization.
- Nutrition data from different sources uses different bases, serving sizes, units, and update dates.
- Stale or incorrectly scoped prices damage trust faster than limited coverage does.

### Privacy and safety risk

- Weight, objectives, dietary exclusions, training history, and inferred health information require data minimization, explicit purposes, strong access controls, retention limits, export/deletion, and privacy-by-design.
- Allergens and health-oriented advice cannot rely on uncertain third-party normalization. The original package label remains authoritative.
- Recommendation systems can accidentally make medical claims or encourage unsafe restriction.

## Initial prototype success criteria

The feasibility prototype succeeds only if it produces evidence for a go/no-go decision. Suggested gates are:

### Access and rights

- a written source register records access method, owner, applicable terms, robots policy, intended use, retention, display, image, and redistribution status;
- at least one plausible production path exists: retailer permission/feed, a licensed provider, or legal advice supporting the narrowly defined use;
- no CAPTCHA bypass, credential sharing, or mobile-app reverse engineering is required.

### Coverage and correctness

- 200–1,000 packaged listings are ingested from one or two sources in a defined area;
- a two- to four-week run achieves at least 95% scheduled-job success and less than 5% parser/data-contract failures;
- a manual sample confirms at least 98% of displayed prices and at least 95% of promotion dates/conditions where present;
- every price has a source, channel/location scope, and observation timestamp;
- high-confidence automatic product matches achieve at least 98% precision, with false merges below 1%; uncertain matches remain separate;
- GTIN exposure rate, nutrition completeness, image-rights status, and location-dependent differences are measured rather than assumed.

### User value

- at least 10–20 pilot users can find and save common items, build a list, and understand where/when each price was observed;
- users report that the limited but transparent coverage is preferable to visiting the underlying sources manually;
- saved-product and shopping-list workflows create repeat use before nutrition or meal planning is introduced.

### Operational viability

- a connector can be changed and redeployed independently within the modular application;
- source traffic is cached, rate-limited, observable, and within the approved policy;
- estimated data licensing plus ingestion cost supports at least one credible monetization model.

## Product decision rule

Proceed from feasibility into a public grocery-tracking MVP only when both conditions are true:

1. the prototype demonstrates acceptable freshness, correctness, location scoping, and matching quality; and
2. there is a defensible contractual or legal basis for the intended commercial access and display.

Technical success without a sustainable data right is a research result, not a product foundation.
