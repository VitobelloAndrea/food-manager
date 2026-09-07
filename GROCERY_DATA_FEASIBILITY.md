# Grocery Data Acquisition Feasibility — Italy

Status: initial technical and commercial feasibility study  
Research cutoff: 2026-08-30  
Scope: public, read-only research; no aggressive crawling, account automation, access-control bypass, or production authorization is implied.

## Executive verdict

The product is **technically feasible in a deliberately narrow pilot and commercially conditional at scale**.

Italian retailer websites expose enough structured information to prototype catalogs, product details, published prices, unit prices, promotions, and—in some cases—online-channel availability. Open Food Facts and commercial label services can improve GTIN, ingredient, and nutrition coverage. There is, however, no single documented public API found in this research that lawfully provides complete, current, store-level product, price, promotion, and stock data for the major Italian chains.

The most important conclusion is:

> Public web data can prove the product mechanics, but a monetized, reliable service should be based on retailer permission, a licensed feed/provider, or a carefully reviewed source-specific legal basis—not an undocumented endpoint portfolio alone.

Prices are not a simple property of a product. They may be scoped to an online service, fulfillment store, postcode/address, cooperative, physical store, leaflet area, loyalty program, or promotion period. “Available” usually means orderable from the selected online fulfillment context, not physically present on a shelf.

Recommended internal experiment: **Carrefour Italia + CoopShop + Open Food Facts**, 100–200 packaged items, two service locations, one low-frequency observation per day for 14–28 days. This combination tests a GTIN-rich product page, a structured retailer catalog/store system, exact location scoping, promotion parsing, and cross-source product enrichment. Keep it private until the access and display rights are resolved.

## How to read this study

### Access classifications

- **Documented and supported API/feed:** the provider publishes developer documentation and an intended use or contract.
- **Undocumented web API:** structured JSON used by a retailer website/app, without a public developer commitment. It may be technically accessible but can change, be restricted by terms, or require context/protection tokens.
- **HTML/embedded-data extraction:** data is read from public pages or their server-rendered state. It is still subject to contract, database, copyright, trademark, robots, and operational constraints.
- **Third-party aggregation:** another company supplies data or a wrapper. Its service contract must explicitly cover provenance and the customer's intended display/redistribution; paying the intermediary does not by itself create rights in the retailer's source data.

### Limits of the findings

- “No public API found” means no documented developer program was found in the sources reviewed as of the cutoff; it is not proof that no private partner feed exists.
- Endpoint behavior was sampled at very low volume and can depend on cookies, location, IP reputation, login, or A/B configuration.
- A successful request is evidence of technical reachability only.
- Legal observations are risk identification, not legal advice. Italian counsel should review the exact implementation, terms, licenses, and commercial display model.

## Source assessment matrix — retailers

No researched retailer offered a documented, self-service public catalog-and-price developer API. The primary retailer rows below therefore describe public sites and the structured interfaces that serve them.

| Source | Access method | Authentication | Products | Prices | Store-specific prices | Promotions | Availability | Nutrition | Product identifier | Rate limits | Geographic limitations | Stability | Legal / ToS considerations | Implementation complexity | Recommendation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Esselunga | Public HTML plus undocumented Angular JSON/XHR; store directory JSON | Catalog pages can be public; session/location required; store visit triggered CAPTCHA in test | Rich online catalog | Yes after applicable service context | Yes/likely fulfillment-store or service scoped; flyers explicitly store selected | Yes, with dates where exposed | Online-channel value, not shelf stock | Product detail can include ingredients and nutrition | Esselunga SKU; GTIN not consistently exposed | Not published | Online delivery/locker/drive coverage; store-dependent | Low–medium technically, low contract stability | No public developer API found; robots restrict search/state paths; CAPTCHA is a hard stop; permission needed for systematic/commercial reuse | High | **Investigate/partner**; do not build MVP on CAPTCHA bypass |
| Carrefour Italia | Server-rendered public catalog/product pages; site XHR; commercial third-party wrappers exist | Basic catalog public; address/service context and cookies for local fulfillment; WAF/Turnstile present | Rich catalog | Yes, including unit/reference price | Online price can differ from physical pickup store; fulfillment store assigned from CAP | Yes, discount and validity often visible | Online orderability after context | Strong: ingredients, allergens, nutrition, origin on many pages | EAN/GTIN often in product URL plus internal data | Not published | Italian e-commerce service areas and assigned stores | Medium; public HTML relatively inspectable, context/WAF can change | Retailer terms explicitly distinguish online/store prices; no public data license found; third-party wrapper is not retailer permission | Medium–high | **Use for internal POC / seek agreement** |
| Unes / U2 | Server-rendered SAP Commerce product pages; Algolia-backed client search; undocumented endpoints | Product detail public; CAP, selected store, and service held in session; account mainly for ordering | About 10,000 claimed; rich detail | Yes | Site explicitly warns prices/products change with service/store | Yes | Online orderability in selected context | Ingredients, allergens, nutrition frequently present | Retailer product ID; GTIN not observed reliably | Not published; Algolia limits/key policy unknown | Supported Unes/U2 online areas | Medium; common commerce stack but private search configuration | Public robots is comparatively permissive for catalog, but no reuse license/public API found; get permission before systematic publication | Medium | **Investigate**; strong second-wave store-context candidate |
| CoopShop | Undocumented Vue/EBSN JSON APIs plus public frontend | Catalog/store directory calls worked anonymously; exact warehouse/store selection is stateful; reCAPTCHA loaded | Structured product catalog | Endpoint exists, but no useful price until service/store context | Designed around warehouse/store/service; coverage depends on participating cooperative | Flyer and product-promotion endpoints exist | Contextual online availability | Variable by record | Internal ID and barcode/GTIN present in sampled JSON | Not published | CoopShop participants, not all Italian Coop; multiple cooperatives/services | Medium technically; group coverage and state selection reduce stability | No public developer API/license found; federation means permissions may not be group-wide | High for production; medium for catalog POC | **Internal POC / partner**; do not claim national Coop coverage |
| Conad | Server-rendered AEM pages plus undocumented AEM/OCC-style APIs | Public master pages; store selection uses CAP/proximity and protection token/reCAPTCHA | Rich master catalog | Often hidden/zero until point-of-sale context | Explicitly varies by selected store; six main cooperatives and independent retailers | Yes after selected store; conditions differ | Contextual online value | Ingredients/nutrition available on many details | Conad internal product code; GTIN not consistently visible | Not published | Stores/services by local cooperative | Low for unsupported integration; protection/federation increase change surface | Local seller/cooperative terms apply; no public data API; do not circumvent protection controls | High | **Investigate/partner; avoid as first connector** |
| Lidl Italia | Server-rendered promotional/product pages and digital flyers; private Lidl Plus app interfaces | Public offers no login; store selection; Lidl Plus requires account/app tokens | Promotional assortment, not a complete e-grocery catalog | Published offer prices | Offers ask for/select a store; exact scope must be retained | Strong weekly/app offer data; loyalty conditions matter | “While stocks last”/offer presence, not dependable stock | Limited/inconsistent on offer pages | Lidl/internal product or barcode data may exist, not a dependable exposed GTIN join | Not published | Italy; store and Lidl Plus context | Medium for public flyers, low for private app APIs | Public offer reuse still needs review; app reverse engineering/customer automation is out of scope | Medium for offers; very high for full catalog | **Use/investigate only for permitted flyer subset; avoid app reverse engineering** |
| ALDI Italia | Server-rendered Nuxt pages with embedded structured state/JSON-LD and product/category sitemaps | None for public catalog; store can be selected; friendly-CAPTCHA components exist | Broad public product catalog | Current/reference/unit prices frequently published | Many promotions are national; assortment/availability can vary by store | Strong current/upcoming offer dates | Published/offer availability, not verified shelf stock | Fields exist but are frequently incomplete | ALDI SKU in URL/state; not safely assumed to be GTIN | Not published | Italy; advertised offer and assortment limitations | Medium–high for public HTML/embedded state | No public API/data license; favorable crawl exposure does not grant redistribution rights | Low–medium | **Best quick catalog POC; investigate commercial rights** |
| SPAR Italy / Despar / Eurospar / Interspar | Public server-rendered brand/product pages, store pages, digital flyers; internal `/api_despar/` disallowed by robots | Public pages; store chosen for flyers | Private-label/product-line data; no unified full catalog found | Primarily flyers, not full continuous prices | Store pages attach active flyers; regional operators differ | Strong flyer channel | No reliable full-stock signal | Some branded product/label data | Internal IDs; GTIN coverage unclear | Not published | Regional Despar operators/store networks | Low for a unified integration | Robots explicitly disallows `/api_despar/`; regional rights and data ownership need clarification | High | **Partner for feeds/flyers; avoid disallowed internal API** |
| Pam / Pam Panorama | Public server-rendered Pam a Casa catalog/product/search pages | Location/postcode/service context; ordering requires account | Rich online catalog in covered areas | Yes, including unit/reference price | URLs/session identify delivery postcode/city; Pam says online uses store prices/offers | Yes, discount and expiry visible | Online-channel orderability | Ingredients/nutrition on product detail where present | Retailer product ID; GTIN not consistently observed | Not published | Pam a Casa serves a defined set of provinces/cities | Medium; useful pages but narrower reach/WAF uncertainty | No public developer API or reuse license found; validate whether “same as store” applies to selected fulfillment context | Medium | **Investigate as second POC/wave** |

## Source assessment matrix — product, nutrition, price, and promotion providers

| Source | Access method | Authentication | Products | Prices | Store-specific prices | Promotions | Availability | Nutrition | Product identifier | Rate limits | Geographic limitations | Stability | Legal / ToS considerations | Implementation complexity | Recommendation |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Open Food Facts | Documented API and bulk database exports | Reads generally no auth; identify client with custom User-Agent; account for writes | Crowdsourced branded foods | Not in core product API | No | No | No | Strong when contributed; completeness/accuracy not guaranteed | Barcode/GTIN primary | Product read 15/min/IP; search 10/min/IP; use bulk export at scale | Global, uneven by market/product | High API stability; variable content quality | Database ODbL; contents and images have separate terms, attribution/share-alike implications; packaging rights may remain | Low API, medium license/data-quality design | **Use for enrichment, not authoritative price** |
| Open Food Facts Open Prices | Documented API, bulk data, community proof workflow | Some reads public; account/API token for contributions and protected operations | References OFF products | Yes, contributed observations | Location can reference a store | Can represent price/discount observations | Not authoritative stock | Via linked OFF product | Barcode plus price/location IDs | Published API policy applies; design for bulk/caching | Global; sparse Italian coverage likely | Platform stable; coverage is community-dependent | ODbL and contribution/proof rules; not a complete retailer feed | Low technical, high coverage uncertainty | **Use as supplemental/user-contributed source** |
| GS1 Italy Immagino | Commercial B2B digital-twin/label service | Contract/subscription | Strong Italian CPG label catalog; roughly 151k products reported by Dec 2025 | No | No | No | No | Strong label transcription, images, ingredients, allergens, nutrition, origin | GTIN | Contractual | Italy/participating products | Expected high under contract | Commercial license governs storage, display, images, derived use, and redistribution | Medium onboarding, low–medium integration | **Preferred commercial product-content lead; contact early** |
| Verified by GS1 | Documented lookup service/API depending plan | Account/API credentials | Identifier/company verification, not a grocery catalog feed | No | No | No | No | Limited identity attributes | GTIN/GLN | Free single-GTIN lookup reported at 30/day; API plans differ | Global GS1 registry | High | GS1 terms and plan restrictions; validation is not catalog redistribution | Low | **Use for sampled GTIN validation, not bulk enrichment** |
| CREA food-composition databases | Public website/download/research database; no production API identified | Generally public browsing | About 900 generic Italian foods, not retailer packages | No | No | No | No | Detailed generic composition, about 120 components | Food/database codes, not GTIN | Not stated | Italian foods | Institutional data stable; integration contract unclear | Confirm download, attribution, modification, and commercial-reuse rights with CREA | Medium | **Investigate for generic recipe nutrition** |
| IEO BDA food-composition database | Public research interface; no general API identified | Public interface/account conditions may apply | About 1,100 generic foods | No | No | No | No | Detailed generic composition | BDA food code, not GTIN | Not stated | Italy-focused | Institutionally maintained | Review site/database license before application use | Medium | **Investigate as generic-food alternative** |
| USDA FoodData Central | Documented REST API and downloads | API key | Branded and generic US food data | No retail-current price | No | No | No | Extensive nutrients | FDC ID; GTIN/UPC for some branded records | Default 1,000 requests/hour/IP | US-centric | High/supported | Data is CC0/public domain; third-party branded content caveats should still be reviewed | Low | **Use as generic fallback, not Italian retail master** |
| EuroFIR FoodExplorer/food data | Commercial/member database and services | Subscription/account | Generic and national food-composition datasets | No | No | No | No | Strong standardized composition | EuroFIR/food codes, not retail GTIN | Contractual | European coverage varies | High under contract | Subscription/license governs commercial use | Medium | **Investigate if meal-planning accuracy justifies cost** |
| ShopFully network (DoveConviene, PromoQui, VolantinoFacile, Tiendeo) | B2B retail-media/drive-to-store platform and consumer flyer apps; no self-service public catalog API found | Commercial partnership | Flyer/offer products across retailers | Promotional prices | Flyers/stores can be location-linked | Core strength | Usually offer presence, not stock | Limited | Retailer/flyer IDs; GTIN uncertain | Contractual | Broad Italy/Europe coverage, retailer-dependent | Potentially high under a feed agreement | Must negotiate consumer display, derived comparison, historical retention, images, and redistribution | Medium | **Contact for licensed flyer/feed partnership; do not scrape apps** |
| Everli | Consumer marketplace/catalog tied to selected supermarket | Consumer account/service location; partner arrangements private | Catalog for participating stores | Marketplace/online prices | Selected supermarket/service | Yes where offered | Online marketplace availability | Variable | Platform/retailer IDs; GTIN uncertain | No public developer limit | Covered cities/stores | Unsupported for third-party integration | Consumer terms do not create API/redistribution permission; marketplace price may differ from shelf | High without partnership | **Partnership only; avoid consumer-site scraping** |
| NIQ scanner/market data | Commercial datasets/services | Contract | Large CPG measurement catalog | Sales/pricing analytics | Store/market granularity depends on contract | Market/promotion analytics | Sales proxy, not live stock | Limited label content | GTIN often central | Contractual | Market/panel dependent | High under contract | Usually analytics and tightly licensed; consumer-facing row-level redistribution may be unavailable | High cost/onboarding | **Commercial investigation, not assumed MVP feed** |
| DataWeave or similar retail-intelligence vendor | Commercial web-data/pricing service | Contract/API credentials | Retailer catalog and matching services | Yes where contracted | Channel/location depends on coverage | Yes | May expose online availability | Variable | Vendor/source IDs; match graph | Contract/SLA | Retailer and market dependent | Higher than self-maintained scraper if contracted | Require provenance, source authorization position, SLA, historical rights, display/redistribution rights, and termination/export terms | Medium integration, potentially high cost | **Request proposal; no automatic legal safe harbor** |
| Pepesto | Independent paid normalized grocery API sourced from retailer sites | API key/credits | Claims a curated 1,000–2,000 Esselunga SKUs and Conad support | Current/unit/promotion price claimed, daily refresh | Location/store coverage unclear | Yes where captured | Claimed catalog availability, not shelf stock | Recipe/product tags; label-depth unclear | Provider/source URL and retailer IDs; GTIN coverage unclear | Contract/pricing plan | Selected supported chains/countries | Better client contract than self-scraping; underlying source can still change | Provider says it uses regular public visitor data and not a special retailer agreement; verify underlying reuse/display rights, SLA, provenance, indemnity, and checkout claims | Low–medium integration; medium–high diligence | **Trial as build-vs-buy benchmark, not presumed licensed retailer feed** |
| Parse.bot / Apify / similar retailer wrappers | Independent extraction APIs/hosted actors | Provider account/API key | Chain-specific catalog/detail claims | Yes where public source exposes it | Depends on actor; often unclear | Often | Online signal only | Varies; Carrefour wrapper claims label data | Retailer SKU and sometimes EAN | Provider plan | Per actor/retailer | Maintainer-dependent; no retailer support | Paying for extraction does not grant retailer data/image/redistribution rights; inspect actor code, owner, retention, security, and contract | Low to consume, high diligence | **Benchmark or internal prototype only unless rights are warranted** |
| PrezzoDB | Public comparison site; own periodic collection from retailer sites and flyer OCR; no public API found | Consumer account for some features | Partial catalog across 11 chains | Daily for direct-site sources; flyer cadence otherwise | Currently Milan/Lombardy focus, not complete per store | Yes | Not a live-stock source | Not stated | Internal product matching; identifier coverage not published | No public developer limits | Milan and Lombardy currently | Operating comparison product, but external feed/SLA unavailable | Copyright/site terms apply; its methodology is market evidence, not permission to copy its database | High without partnership | **Competitor/validation reference; contact for partnership, do not scrape** |
| SpesaChiara | Beta consumer comparison/community and receipt/user contribution; no public API found | Account; GPS verification for user submissions | Claims chain/product comparison | Daily/bot/community claims | Location and store-oriented | Yes | Not dependable stock | Not stated | Internal product records; no documented GTIN contract | No public developer limits | Claims Italy-wide; beta/sample data must be validated | Unproven from public page | All-rights-reserved terms; user/GPS/receipt data adds privacy and provenance obligations | High without partnership | **Monitor/validate competitor; not a source assumption** |
| Altroconsumo supermarket survey | Periodic in-store research and published price indices/methodology | Public articles; commercial research access by agreement | 125-category sample, including packaged and fresh | Periodic sampled shelf prices; public output is mainly indices/rankings | Surveyed stores/cities | Includes generally available promotions under methodology | Sample presence, not live stock | No | Methodology uses normalized EAN for packaged products | Not an API | 1,150 stores in 67 cities in the 2025 survey | High research quality, low operational freshness | Survey/database content is protected; row-level consumer-app feed would require an agreement | High without partnership | **Use as methodology/validation benchmark; inquire about B2B data** |

### Official API, feed, and affiliate conclusion

This research did not find a documented self-service product/price API, downloadable product feed, or affiliate API for any of the nine retailer groups. Private supplier feeds, brand portals, media feeds, and affiliate/deep-link agreements may exist, but they are business relationships rather than public developer access. Loyalty programs are not affiliate APIs, and a checkout/deep link is not permission to retain the underlying catalog.

The partnership request should separate five rights that are often bundled incorrectly:

1. machine access to catalog and commercial observations;
2. caching and historical retention;
3. consumer display, comparison, and alerting;
4. images, descriptions, trademarks, and attribution;
5. affiliate deep links, cart handoff, or commission tracking.

A retailer may approve one and reject another. Product recommendations must disclose affiliate relationships and keep organic ranking independent unless a placement is clearly labeled.

### Existing comparison products, scrapers, and hosted wrappers

[PrezzoDB's methodology](https://prezzodb.it/metodologia/) is especially relevant market evidence: it says it collects daily structured site prices or extracts flyer images, keeps price history, uses confidence-based human review, covers 11 chains, and currently limits itself to Milan/Lombardy with incomplete assortments. That validates the technical workflow and the wisdom of a narrow geography; it does not expose a public feed or answer the rights question for Food Manager.

[SpesaChiara](https://spesachiara.com/) presents a beta comparison/community model with daily bot checks, user reports, receipt scanning, local stores, alerts, and history. Its public page also contains illustrative/zero-state data and says company information is being updated, so claims should be validated before treating it as established coverage. It is useful competitor discovery, not a data dependency.

[Altroconsumo's 2025 survey](https://www.altroconsumo.it/alimentazione/fare-la-spesa/speciali/supermercati-dove-fare-la-spesa-per-risparmiare) measured about 1.6 million prices in 1,150 stores and 67 cities. Its methodology shows that point-in-time, in-store coverage is possible with a major field operation and that location materially affects comparison. Its public output is an index/research product rather than a fresh row-level API.

The open-source [Esselunga scraper](https://github.com/bringonthestorm/Esselunga-scraper) and hosted services such as [Pepesto](https://www.pepesto.com/supermarkets/esselunga/), [Parse.bot's Carrefour wrapper](https://parse.bot/marketplace/59e86df2-3fcd-4364-a2df-1d135d4275ef/carrefour-it-api), and an [Apify Esselunga actor](https://apify.com/studio-amba/esselunga-it-scraper) show that structured extraction is reproducible. They do not show retailer authorization. The first two questions for any vendor are “what rights do you grant for the proposed consumer display?” and “what is your basis for granting them?” Technical convenience comes after those answers.

No mature, retailer-supported open-source connector suite was found. Unlicensed community code is best used to understand likely fields and maintenance patterns, then independently reviewed—not copied blindly into production.

## Retailer findings

### Esselunga

**What is exposed.** The [Esselunga online-shopping FAQ](https://spesaonline.esselunga.it/commerce/nav/supermercato/customer-faq) says product details can include unit price, descriptions, nutritional values, and ingredients. The [flyer page](https://www.esselunga.it/it-it/promozioni/volantini.cco.html) asks the user to choose a store, establishing that at least flyer/promotional scope is store-specific. The public store-directory JSON currently lists stores and services.

The shopping frontend is an Angular application. Its JavaScript references structured resources for search facets, suggestions, product details, onboarding, address suggestions, and store/service context. A low-volume test could initialize a session, validate a Milan postcode, and obtain street suggestions. Attempting to enter the selected shopping context returned a CAPTCHA-validation failure. That control must be treated as an explicit boundary, not an engineering challenge to bypass.

The [online-shopping robots file](https://spesaonline.esselunga.it/robots.txt) restricts several search, visit/state, account, and related routes. A community [Esselunga scraper](https://github.com/bringonthestorm/Esselunga-scraper) demonstrates that developers have used the structured web flow, but it is unofficial, unlicensed, and cannot establish commercial permission or reliability.

**Price scope.** Store flyers are selected per store. Esselunga's FAQ also distinguishes online services and notes that store promotions are usually—but not invariably—available online. Therefore the model should treat online service/store prices and physical-store promotions as different scopes even when their values coincide.

**Assessment.** The source is data-rich but high-risk as an unsupported production dependency. Seek a retailer feed/affiliate partnership. Do not automate the protected store-entry flow.

### Carrefour Italia

**What is exposed.** Carrefour category pages such as [latte](https://www.carrefour.it/spesa-online/uova-latte-e-latticini/latte/) are server-rendered and expose product name, package, current/reference price, unit price, discount, promotion end date, and an availability state. Product pages commonly put the GTIN directly in the URL; this [Zymil product page](https://www.carrefour.it/p/zymil-latte-uht-senza-lattosio-buono-digeribile-1000-ml/8002580004166.html) also exposes ingredients, allergens, nutrition, origin, and commercial fields.

The [online-service guide](https://www.carrefour.it/guida-servizi-spesa-online.html) requires an address and service choice. Carrefour support says the fulfillment point is automatically associated with the CAP and cannot simply be chosen by the user. Cloudflare Turnstile is present, so a stateful location test is more fragile than parsing a public master page.

**Price scope.** Carrefour's [general conditions of sale](https://www.carrefour.it/condizioni-generali-di-vendita.html) state that online prices can differ from those in the physical pickup store, and website/app promotions can differ from in-store promotions. The seller can be a Carrefour-owned or affiliated independent store. A generic page price must therefore be labeled as a published online observation unless it was captured under a known address/service context.

**Third parties.** Services such as [Parse.bot's Carrefour API](https://parse.bot/marketplace/59e86df2-3fcd-4364-a2df-1d135d4275ef/carrefour-it-api) offer paid wrappers and claim product/store/promotion endpoints. They are independent products. Before using one, require written answers on retailer authorization, permitted consumer display, historical storage, images, indemnities, source-change handling, and data export after termination.

**Assessment.** Carrefour is among the easiest sources for a GTIN-backed product-card experiment. Exact local online pricing remains an address/session problem, and physical shelf price is explicitly different.

### Unes / U2

**What is exposed.** [Unes online shopping](https://www.spesaonline.unes.it/) asks for a CAP and then a supermarket/service; it advertises roughly 10,000 products. Server-rendered product details, such as [U! Risoni](https://www.spesaonline.unes.it/u2/Dispensa-salata/Pasta/Pastina/Risoni-n-26-U%21-Confronta-e-Risparmia/p/9311), expose a retailer ID, name, brand, pack, price/unit price, availability, ingredients, allergens, and nutrition. Search is a client-side Algolia component, while details use a SAP Commerce/Hybris-style site.

Product detail appears readable without an account, but a CAP, chosen store, and fulfillment mode establish the commercial context. CSRF/session state exists for state changes. An exposed Algolia index configuration is not a public data API; its key and quota policy must be verified with the owner.

**Price scope.** The interface warns that changing service or store changes prices and products. Unes [conditions of sale](https://www.unes.it/it/condizioni-di-vendita) say online prices/promotions can differ from the store, while the [customer-care flow](https://www.spesaonline.unes.it/customercare) describes store and service selection. Preserve both selected store and service in each observation.

**Assessment.** Technically promising for store/service-scoped online data, with richer product detail than several competitors. Lack of a supported API and uncertain GTIN exposure keep it at “investigate.”

### Coop

“Coop” is not one uniform online catalog. CoopShop, EasyCoop, and regional/cooperative services have different coverage and sellers. [CoopShop's point-of-sale page](https://www.coopshop.it/page/punti-vendita), [EasyCoop support](https://supporto.easycoop.com/hc/it/articles/5192608898973-Come-posso-fare-un-ordine-su-EasyCoop), and the separate [Coop Master Puglia terms](https://spesaonline.coopmasterpuglia.it/app/termsandcondition) illustrate the fragmentation.

**What was validated.** CoopShop is a Vue frontend over undocumented EBSN JSON routes. In a low-volume anonymous check:

- `/ebsn/api/products?q=pasta&page=1&page_size=2` returned paginated structured products, internal IDs, categories, images, availability fields, and barcodes/GTINs;
- `/ebsn/api/store/list` returned participating cooperative entities and delivery services;
- `/ebsn/api/warehouse-locator/search` returned warehouses/stores, addresses, coordinates, and service metadata;
- JavaScript references product-price, flyer, store, product-suggestion, and related endpoints.

Prices were not meaningful before store/warehouse context was established. A fresh-session store-selection attempt returned a generic error; no protection was bypassed. The site loads reCAPTCHA Enterprise.

**Price scope.** Catalog, price, availability, and promotions must be attached to a specific CoopShop cooperative/service/warehouse context. Even a perfect CoopShop connector would not justify “all Coop Italy” coverage.

**Assessment.** An excellent internal technical experiment because it exposes barcodes and location structure, but a difficult commercial integration because of state selection, unsupported APIs, and cooperative boundaries.

### Conad

**What is exposed.** Conad product pages, such as [Conad Risoni 500 g](https://spesaonline.conad.it/p/conad-pasta-di-semola-di-grano-duro-n26-risoni-500-g--300958), can expose name, package, ingredients, and nutrition before store selection. The visible stable identifier is often a Conad product code rather than GTIN. The AEM frontend embeds product data and calls undocumented store, access, timeslot, cart, and SAP Commerce-style resources.

Store selection invokes a protection endpoint and Google reCAPTCHA Enterprise. Those controls rule out a simple unattended public-API assumption.

**Price scope.** Conad's [conditions of sale](https://spesaonline.conad.it/condizioni-di-vendita) explain that the network includes six major cooperatives and independent retailers, and that a point of sale is selected using proximity to the CAP. The [products and promotions FAQ](https://spesaonline.conad.it/faq-e-supporto/prodotti-e-promozioni) says prices and promotions may vary between selected stores.

**Assessment.** A public master catalog may aid research, but precise price integration is high complexity and permissions may be cooperative/store-specific. Do not make Conad the first production connector.

### Lidl Italia

**What is exposed.** Lidl's public [weekly offers](https://www.lidl.it/c/offerte-settimanali/s10026388) and product/offer pages show current/reference prices, unit prices, dates, and store selection for promotional products. This is an offer catalog, not evidence of a complete everyday e-grocery assortment.

The [Lidl Plus terms](https://www.lidl.it/c/termini-e-condizioni-lidl-plus/s10057914) describe account-based, personalized offers and purchase-linked functions. Private mobile calls may contain richer barcode, coupon, or store data, but reverse-engineering authenticated app interfaces creates disproportionate contract, privacy, credential, token, and maintenance risk.

**Price scope.** Separate public weekly offer, selected-store offer, Lidl Plus member/personalized coupon, and actual shelf price. “While stocks last” is not a stock API.

**Assessment.** Potentially useful for a licensed flyer/offers feature. It is one of the hardest sources for the requested full catalog, ordinary price, and stock model.

### ALDI Italia

**What is exposed.** ALDI publishes a broad [product catalog](https://www.aldi.it/prodotti) with category and product pages. A product such as [Primana white beans](https://www.aldi.it/prodotto/primana-fagioli-bianchi-lessati-000000000000755017) exposes package and commercial details. The Nuxt server-rendered response includes embedded product state and JSON-LD with SKU, brand, pack, price, categories, assets, stock/offer fields, and schema slots for ingredients/allergens/nutrition, although label completeness varies.

The long numeric URL/state identifier must be treated as ALDI's SKU unless independently validated as a GTIN. Its length alone is not proof of barcode identity. Product/category sitemaps make discovery straightforward; friendly-CAPTCHA components and store selection still mean protected flows should be left alone.

**Price scope.** ALDI's [online flyer page](https://www.aldi.it/volantino-online) says most promotions are national while availability can vary by store and quantity. The catalog also warns that assortment can vary. Store-level shelf stock is not exposed reliably.

**Assessment.** Probably the quickest source for a public catalog/offer parser and national-published price prototype, but weaker for exact store price and cross-retailer GTIN matching. Seek permission before public/commercial reuse.

### Despar, Eurospar, and Interspar

SPAR Italy is [known locally as DESPAR Italia](https://spar-international.com/country/italy-2/) and sub-licenses regional partners, so the user's “Spar” target is covered here rather than treated as a separate national e-commerce source.

**What is exposed.** [Despar](https://www.despar.it/) provides store pages, digital flyers, and private-label product-line content such as [Vital](https://www.despar.it/it/linea-prodotti-a-marchio/vital). A [store page](https://www.despar.it/it/punto-vendita-eurospar/28/ora/) associates flyers with a specific outlet. The site is server-rendered, but its robots policy explicitly disallows `/api_despar/`; that internal route should not be used.

**Price scope.** Flyer/store and regional operator are essential dimensions. Despar includes multiple regional organizations, so a single national price catalog should not be assumed.

**Assessment.** A partnership for retailer-supplied flyer/product feeds is more credible than reverse-engineering. Useful private-label master data may be available separately from prices.

### Pam / Pam Panorama

**What is exposed.** [Pam Panorama](https://www.pampanorama.it/) links to [Pam a Casa](https://www.pamacasa.pampanorama.it/), which covers a defined group of provinces/cities. Public category/search pages expose product, current/reference/unit price, discounts, and expiry. Product detail pages, for example [this postcode-scoped record](https://www.pamacasa.pampanorama.it/spesa-consegna-domicilio/20147/prodotto/-iv-ricetta-croccante-gr-230-1362674), can expose ingredients and nutrition.

Location appears in the URL/session and the site explicitly offers a change-delivery-city flow. Pam says the online service uses the same prices and offers as the store, but the implementation must still record the particular city/postcode and selected fulfillment context. A retailer product ID is visible; GTIN coverage was not established.

**Assessment.** A promising source for a narrow online-service area and possibly a stronger store-linked price story than national flyer sites. Coverage and authorization need confirmation.

### Other retailers for a later coverage backlog

Do not add more chains to the first experiment. After the source contract and connector pattern are proven, research **Eurospin, MD, Penny, Crai, Bennet, Iper/La grande i, and Selex/Famila/A&O**. Discount and private-label-heavy chains will test product matching without widely shared cross-retailer items; buying groups and regional banners will repeat the Coop/Conad location-and-seller problem. [PrezzoDB's current Milan/Lombardy methodology](https://prezzodb.it/metodologia/) already demonstrates observations for Eurospin, MD, Penny, and Crai, making them sensible partnership or validation leads rather than assumptions about public APIs.

## Scraping and undocumented-interface feasibility

The preferred technical order—only after confirming permission—is:

1. retailer-supported API/feed;
2. contractually supplied third-party feed;
3. stable structured web response used by the public site;
4. embedded JSON/JSON-LD in public server-rendered pages;
5. semantic HTML extraction;
6. browser automation only for a permitted flow that cannot otherwise be represented.

Browser automation is the last choice because it is expensive, slow, visually brittle, and likely to encounter access controls. It should never be used to defeat CAPTCHA, impersonate customers, harvest private mobile APIs, or create artificial accounts.

| Retailer | Rendering | Underlying structured interface | Authentication and location | Anti-bot / dynamic state | Pagination/discovery | Expected stability and maintenance |
|---|---|---|---|---|---|---|
| Esselunga | Angular client application | Search facets, product detail, suggestions, onboarding, store JSON | Public bootstrap; session and address/service context; customer auth for account functions | CAPTCHA blocked store-context test; CSRF/session state; restrictive robots paths | Search/facet pagination in web API; store JSON | **Low stability / high maintenance.** Rich interface but protected location boundary and internal contracts |
| Carrefour | Mostly server-rendered catalog/detail with frontend calls | Structured page state and internal calls; GTIN-friendly URLs | Public detail; address assigns service/store; login for order | Cloudflare Turnstile/WAF, cookies, possible location state | Category/search pagination and discoverable product links | **Medium.** HTML is inspectable; exact-location context and WAF are main costs |
| Unes | Server-rendered details; client Algolia search | Algolia search plus SAP Commerce-style routes | CAP/store/service session; login mainly for checkout | CSRF for state changes; no CAPTCHA encountered in public detail sample | Algolia pagination, category/product links | **Medium.** Familiar stack, but Algolia key/policy and store context are private contracts |
| CoopShop | Vue SPA | EBSN JSON for products, prices, stores, warehouse locator, flyers | Anonymous reads sampled; stateful service/warehouse selection | reCAPTCHA Enterprise loaded; store-selection attempt failed generically | Explicit `page`/`page_size` APIs | **Medium-low for catalog; low for exact prices.** Federation adds operational burden |
| Conad | AEM/server-rendered pages and embedded data | AEM JSON and Commerce/OCC-style internal resources | CAP/proximity selects store; local seller/cooperative | Protection-token call and reCAPTCHA Enterprise | Site search/category, AEM content endpoints | **Low / high maintenance.** Protection plus cooperative variation |
| Lidl | Server-rendered offers/product pages | Page data and site calls; private Lidl Plus app not acceptable target | Public offer/store selection; app account for personalized coupons | App tokens/account; site search controls | Offer/category pages and flyers | **Medium for public offers; unsuitable for full catalog.** App integration would be high-risk |
| ALDI | Nuxt SSR | Embedded `__NUXT_DATA__`, JSON-LD, site API/runtime calls | Public catalog; optional selected store | Friendly-CAPTCHA components on protected flows | Product/category sitemaps and pages | **Medium-high for public catalog.** Straightforward parser, but schemas and incomplete labels change |
| Despar | Server-rendered jQuery pages | Internal API path exists but robots disallows it | Store page/flyer context | No protected flow tested; respect API disallow | Store/product-line pages and flyers | **Low for unified catalog.** Regional and flyer parsing burden; do not use disallowed API |
| Pam | Server-rendered catalog/details | Page data and postcode-scoped routes | Delivery postcode/city and session; login for order | WAF uncertainty; robots fetch returned access-denied rather than policy in test | Search/category pages; URL carries location | **Medium.** Useful structured content but context/coverage must be revalidated often |

### Operational requirements for any approved connector

- Use an explicit, honest User-Agent and contact address unless the source contract specifies otherwise.
- Rate-limit per host and context; start at one request at a time and no more frequently than the business freshness requirement.
- Cache product details, use conditional requests where supported, add jitter, and stop on 401/403/429/CAPTCHA or abnormal error rates.
- Never rotate IPs or identities to evade source limits.
- Separate discovery cadence from price-refresh cadence.
- Validate response schema before writing normalized fields.
- Retain source URL, request context, parser version, timestamps, and raw payload/hash according to the source agreement.
- Run canary fixtures before a full scheduled job and provide a per-connector kill switch.
- Do not infer stock from a page's existence. Map only explicit, scoped availability signals.

## Store-level pricing and location semantics

### Why “the Carrefour price” is not a valid data value

A useful price observation requires at least:

```text
product/listing + retailer + seller/cooperative + channel/service
+ store or fulfillment area (when known) + price conditions
+ valid/observed time + source
```

Retailer terms and site behavior show several distinct scopes:

| Scope | Examples/evidence | Correct interpretation |
|---|---|---|
| National published offer | Most ALDI flyer promotions; some chain campaigns | Published Italian offer, subject to store assortment/stock—not verified shelf price |
| Retailer/channel-wide online | A generic public e-commerce page before address selection | Online published observation with unknown fulfillment context; low confidence for a specific user |
| Region/cooperative | Coop, Conad, Despar organizations | Valid only for the named operator/service, not the national brand |
| Postcode/service area | Pam a Casa location URLs; Unes service selection | Price/catalog for the delivery or pickup context associated with the postcode |
| Assigned fulfillment store | Carrefour assigns based on CAP; CoopShop warehouse/service | Online price/orderability for that fulfillment node; may differ from physical shelf |
| Selected physical store/flyer | Esselunga, Lidl, Despar store flyer selection | Store-linked promotion; not necessarily full catalog or online price |
| Loyalty/member/personal coupon | Lidl Plus and retailer-card offers | Conditional price; store membership/coupon conditions explicitly required |
| Marketplace | Everli or delivery platform | Platform/service observation, potentially including platform-specific pricing—not retailer shelf price |

### Location model

Do not store only `store_id`. Model the location and service dimensions independently:

```text
retailer_location
  location_id
  retailer_id
  source_location_id
  type: physical_store | fulfillment_warehouse | service_area | region | national
  name, address, postal_code, locality, region, country
  latitude, longitude
  parent_location_id
  valid_from, valid_to

sales_channel
  channel_id
  retailer_id
  type: physical | delivery | click_collect | locker | flyer | marketplace | app
  service_code
```

An observation can refer to a physical store, a fulfillment warehouse, a service area, or none when the source only says “Italy.” Do not manufacture a store mapping from proximity alone. Retain the normalized user location separately from the retailer assignment result; the same postcode can map to different stores over time or by street.

### Retrieval sequence

For each approved source:

1. geocode or normalize the user's address locally only as needed;
2. call the retailer's permitted locator/service-selection flow;
3. store the retailer's returned location/service identifier and assignment timestamp;
4. create a context-bound session without user account credentials where possible;
5. fetch catalog/price observations and attach the context;
6. repeat controlled samples using a second address to detect price/catalog differences;
7. expire/re-resolve assignments on a documented schedule.

Location is personal data when tied to a user. The ingestion system should store shared retailer service contexts separately and avoid persisting a precise household address in price records.

### What is realistically available at store level

- **Often feasible:** store directory, coordinates/address, selected online service or warehouse, online catalog, online current/unit price, promotion, and online orderability.
- **Sometimes feasible:** store-specific digital flyer and promotion dates; seller/cooperative identity; loyalty-card conditions.
- **Usually not available publicly:** physical shelf inventory count, real-time shelf availability, every local price, store planogram, or a guarantee that an online fulfillment price equals the shelf price.

The UI should say “Observed online for delivery in 20121 at 09:00” or “Offer in the selected Store X flyer through 3 September,” not “Price at Carrefour.”

## Product identity and the internal product card

### Can EAN/GTIN be the primary cross-retailer key?

GTIN is the best deterministic key for an **exact packaged trade item**, but it should not be the database primary key and cannot be the only matching strategy.

[GS1 defines a GTIN](https://support.gs1.org/support/solutions/articles/43000734283-what-is-a-global-trade-item-number-gtin-) as identifying a predefined trade item that may be priced, ordered, or invoiced. [GS1 Italy's online-selling guidance](https://gs1it.org/assistenza/faq/vendere-online/) explains that recipe, size, packaging, or grouping variants have distinct identities. The [GTIN Management Standard](https://www.gs1.org/1/gtinrules/en/) requires a new GTIN for changes such as declared net content or pack/case quantity in defined circumstances.

That makes a validated GTIN an appropriate exact join across Carrefour, CoopShop, Open Food Facts, and other sources. It does **not** make different package sizes equivalent or tell the system that two different brands are substitutable.

### Cases the identity system must handle

- **Same GTIN at multiple retailers:** one global trade-item product, several retailer listings and price observations.
- **Different sizes:** separate products/GTINs; optionally members of one product family.
- **Multipacks:** separate trade item with `item_count` and inner quantity; do not merge with a single item.
- **Private label:** frequently retailer-exclusive but still a valid global product when it has a GTIN; brand ownership and seller are separate fields.
- **Retailer SKU only:** listing remains unmatched or is matched using conservative brand/name/package evidence and review.
- **Fresh/variable-weight/PLU items:** create a source-specific or generic sellable item with `variable_measure=true`; store per-kg price and avoid false exact cross-retailer merges.
- **Products without exposed GTIN:** keep the listing usable independently; product matching is optional, not an ingestion prerequisite.
- **Similar descriptions:** normalize punctuation, case, abbreviations, language, and units for candidate generation, but require pack and brand agreement before auto-merge.
- **Regional or recipe variants:** separate when label, ingredients, package, or GTIN differs; link with a variant/family relationship if helpful.
- **Bad/reused barcodes:** validate checksum and country-neutral GTIN format, retain source/confidence, and quarantine conflicts rather than overwriting.

### Recommended minimal schema

The schema below improves on a single `product` plus mutable `offer` record by making identifier, provenance, location, and observations first-class.

```text
product
  product_id UUID                     -- internal immutable identity
  canonical_name
  normalized_name
  brand_id nullable
  category_id nullable
  net_quantity_value nullable
  net_quantity_unit nullable           -- UCUM-like controlled unit
  item_count nullable                  -- e.g. 6 in 6 x 125 g
  inner_quantity_value nullable
  inner_quantity_unit nullable
  variable_measure boolean
  variant_description nullable
  status                               -- active, discontinued, disputed
  first_seen_at, last_seen_at

product_identifier
  identifier_id
  product_id
  type                                 -- GTIN_8, GTIN_12, GTIN_13, GTIN_14, other
  value
  source_id
  validated_at nullable
  confidence

brand
  brand_id
  canonical_name
  owner_name nullable

product_label_version
  label_version_id
  product_id
  ingredients_text nullable
  allergens_contains, allergens_may_contain
  origin_text nullable
  valid_from nullable, valid_to nullable
  source_id, observed_at, confidence

nutrition_fact
  label_version_id
  basis_value, basis_unit             -- normally 100 g, 100 ml, or serving
  serving_value nullable, serving_unit nullable
  nutrient_code
  amount, amount_unit

product_asset
  asset_id, product_id
  type, source_url, stored_object_key nullable
  source_id, license_code nullable, attribution nullable
  content_hash nullable, observed_at

retailer_listing
  listing_id
  retailer_id
  retailer_product_id                 -- SKU/source key
  product_id nullable                 -- unresolved is valid
  channel_id nullable
  source_url
  retailer_name, retailer_brand, retailer_pack_text
  first_seen_at, last_seen_at, active
  match_method, match_confidence

commercial_observation
  observation_id
  listing_id
  location_id nullable
  channel_id
  seller_id nullable                   -- affiliate/cooperative/store legal seller
  currency
  current_price
  reference_price nullable
  unit_price nullable
  unit_price_basis nullable            -- kg, l, item, etc.
  promotion_type nullable
  promotion_text nullable
  loyalty_required boolean nullable
  min_quantity nullable
  promotion_start nullable
  promotion_end nullable
  availability_status                 -- in_stock, out_of_stock, orderable, unknown
  availability_scope                  -- online_fulfillment, flyer, physical, unknown
  source_id
  source_observed_at
  ingested_at
  raw_evidence_id nullable

source_record
  source_id, owner, access_class, license_policy_version
  source_url, retrieved_at, parser_version
  payload_hash, storage_reference nullable
```

Monetary columns should use fixed-precision decimals or integer minor units. Units and nutrient codes should use controlled vocabularies. Do not place `price`, `availability`, or a single unversioned `nutrition` blob on the global product.

### Global product versus listing/observation

| Global product/trade item | Retailer listing | Commercial observation |
|---|---|---|
| Canonical brand/name | Retailer's wording/category | Current/reference/unit price |
| Exact package structure | Retailer SKU and URL | Promotion type/conditions/dates |
| Validated GTIN identifiers | Channel association | Location/service/seller |
| Label version: ingredients/allergens/nutrition | Source-specific pack text and images | Online orderability/availability scope |
| Product assets with rights/provenance | First/last seen and active state | Observed timestamp and raw evidence |
| Variant/family relationships | Match method/confidence | Currency and price basis |

An image may appear conceptually global but its reuse right belongs to a source/asset, so image provenance and license cannot be discarded.

### Matching strategy

1. Normalize and checksum-validate all GTIN forms; canonicalize GTIN-12/13/14 without losing the supplied form.
2. Accept exact GTIN only when package evidence is not contradictory.
3. Generate non-GTIN candidates from normalized brand, name tokens, category, quantity, item count, and inner quantity.
4. Score candidates, with hard penalties for size/count/unit contradictions.
5. Auto-accept only the high-precision tier; send the middle tier to review; leave the rest separate.
6. Record match reason, algorithm version, reviewer, and merge/split history.
7. Build `product_family` and `equivalent_to` relationships separately for comparison/substitution.

Measure precision by method and category. A target such as 98% auto-match precision is more important than high recall; false merges corrupt prices, nutrition, alerts, and user trust downstream.

## General-purpose product and nutrition sources

### Open Food Facts and Open Prices

[Open Food Facts API documentation](https://openfoodfacts.github.io/openfoodfacts-server/api/) describes its current API, bulk exports, client identification, community data quality, and published read limits. The barcode product endpoint is documented [here](https://openfoodfacts.github.io/documentation/docs/Product-Opener/v3/products/get-api-v3-product-code/). Use it for GTIN-based enrichment and use bulk exports rather than repeated search calls once the sample exceeds a few hundred products.

Open Food Facts is not authoritative for price or availability, and its crowdsourced record may lag a packaging/recipe update. Each field should retain its source and observation/update date. Do not silently replace a newer retailer label with an older community value.

The separate [Open Prices API](https://prices.openfoodfacts.org/api/docs) models price, location, and proof observations. It is suitable for supplemental/user-contributed observations and perhaps validation, not for promised nationwide freshness.

The [Open Food Facts reuse terms](https://world.openfoodfacts.org/terms-of-use) apply ODbL to the database, a database-contents license to individual contents, and CC BY-SA terms to contributed images, while noting possible underlying packaging rights. Obtain legal guidance on attribution, share-alike, substantial extraction, and whether the normalized database is a derivative or collective database. Preserve a separable OFF enrichment layer and provenance rather than copying all fields into an inseparable proprietary source of truth.

### GS1 Italy Immagino and GTIN validation

[GS1 Italy Immagino](https://servizi.gs1it.org/servizi/immagino/) creates product “digital twins,” including multiple images and label transcription for description, ingredients, allergens, nutrition, origin, storage, and other attributes. The [Osservatorio Immagino](https://gs1it.org/servizi/osservatorio-immagino/) reported approximately 151,000 products by December 2025. It is the strongest commercial lead for authoritative Italian packaged-product content, but it does not solve current retailer price, promotion, or stock.

Request a proposal covering:

- API/feed format and update cadence;
- which GTINs/categories/retailer private labels are included;
- image display/storage rights;
- field-level provenance and historical label versions;
- consumer application display and derived matching rights;
- retention, sublicensing, export, and termination terms;
- minimum fees and startup/pilot terms.

[Verified by GS1 usage guidance](https://support.gs1.org/support/solutions/articles/43000734075/) reports a small free single-GTIN query allowance and is useful for sampled identifier validation, not as a bulk catalog substitute.

### Generic food-composition data

The [CREA food and nutrition databases](https://www.crea.gov.it/en/web/alimenti-e-nutrizione/banche-dati) and [CREA database description](https://creafuturo.crea.gov.it/10525/) cover roughly 900 generic Italian foods and many nutrient components. [IEO's BDA](https://bda.ieo.it/) is another Italy-focused generic-food resource. Neither should be assumed to be a barcoded retail-product API; confirm commercial reuse terms and delivery format.

[USDA FoodData Central](https://fdc.nal.usda.gov/api-guide/) offers a supported API, downloads, a default limit of 1,000 requests per hour per IP, and CC0 data. It is useful for generic recipe ingredients but is US-centric and cannot reliably identify current Italian retail packages.

For meal planning, use this authority order:

1. current package/retailer label for the exact product;
2. licensed or carefully sourced barcode database;
3. generic CREA/IEO/EuroFIR/USDA food composition for a recipe ingredient;
4. clearly labeled estimate.

Never use a generic food record to make an exact allergen claim for a branded product.

## Flyer, delivery, and commercial market-data sources

### Flyer aggregators

[ShopFully](https://shopfully.com/) operates a retail-media/drive-to-store platform, and its [Tiendeo combination announcement](https://shopfully.com/newsroom/shopfully-and-tiendeo-join-forces-to-create-a-european-champion-and-an-international-leading-player-in-drive-to-store/) identifies a network including DoveConviene, PromoQui, VolantinoFacile, and Tiendeo. This makes it a credible business-development contact for promotion coverage.

No self-service public product/price API was found. A partnership must specify whether the feed contains structured products or only flyer creatives/OCR, store/geographic mapping, dates, loyalty conditions, images, GTINs, historical retention, consumer comparison rights, and expected freshness. Scraping consumer flyer applications would inherit the same unsupported-integration and rights problems as scraping retailers.

### Delivery platforms

[Everli's consumer terms](https://it.everli.com/it/termini-di-servizio) describe a marketplace/service relationship, not a public developer license for harvesting retailer catalogs. Glovo and similar services should also be approached as commercial partners. Their prices and availability are platform observations that may differ from shelf prices; model the platform as its own channel/seller context.

### Scanner and retail-intelligence data

[ISTAT's consumer-price FAQ](https://www.istat.it/notizia/faq-domande-frequenti-sui-prezzi-al-consumo/) says official statistics use weekly scanner data from roughly 4,300 stores and 19 large-distribution groups, with GTIN-level sales/quantity data obtained through NIQ after retailer authorization, alongside web-scraped prices. This proves that fine-grained Italian scanner data exists; it does not make the raw feed open for a consumer product.

NIQ, Circana, DataWeave, and similar vendors may offer reliable measurement or web-derived price services. Ask whether the contract permits:

- row-level price display to consumers rather than aggregate analytics;
- store/service identifiers and timestamps;
- alerts and historical storage;
- retailer names, product images, and source URLs;
- derived cross-retailer comparisons;
- caching/export after contract termination;
- an SLA, corrections, and source discontinuation notice;
- startup pricing that works before national scale.

## Legal, contractual, and operational considerations

### Website terms and contracts

Review the exact terms for every hostname, app, account, retailer cooperative, and service. A retailer's consumer shopping terms may restrict automated access or reuse even when the page is public. A private partner feed may have different and more useful rights. Record the version/date reviewed and re-review it when access method or product use changes.

Do not create accounts, accept consumer terms, or use loyalty credentials on behalf of a crawler without specific review. Do not bypass CAPTCHA, WAF, CSRF, tokens, or technical limits. An undocumented endpoint's lack of authentication is not an invitation or a license.

### EU database rights and text/data mining

The [EU Database Directive 96/9/EC](https://eur-lex.europa.eu/legal-content/EN/LSU/?uri=celex%3A31996L0009) provides copyright protection for qualifying selection/arrangement and a sui generis right protecting substantial investment in obtaining, verifying, or presenting database contents. Repeated or systematic extraction/reuse can matter even when individual facts such as a price are not copyrighted.

The [Digital Single Market Directive 2019/790](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32019L0790) contains text-and-data-mining exceptions with conditions and rights-reservation mechanisms. A commercial consumer price-republication service should not assume that a TDM exception authorizes its full acquisition, database creation, or public display. Obtain advice on Italian implementation, lawful access, rights reservation, contract terms, and the difference between analysis and redistribution.

### Robots.txt

[RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html) states that robots rules are crawler instructions, not access authorization. Therefore:

- an `Allow` rule is not a data license;
- a `Disallow` rule should be treated as a strong operational warning and honored absent explicit permission;
- a missing/unreadable robots file does not remove contract or database-right obligations.

### Copyright, product images, and trademarks

Product photos, flyer art, descriptions, and recipes may be copyrighted even when numeric price facts are not. Retailer and brand marks can usually be referenced nominatively only within trademark/unfair-competition limits; logo use, endorsement implications, and advertising presentation need review. Prefer source-hosted images only if hotlinking and display are allowed, or licensed images with recorded terms. Provide takedown/correction processes.

### Pricing and promotion presentation

Capture the displayed current price, reference/previous price, unit price, dates, multibuy quantity, loyalty/coupon requirement, channel, and observation time separately. Do not calculate or advertise a discount when its legal/display basis is uncertain. Preserve retailer wording for special conditions and visually distinguish stale observations.

[Directive (EU) 2019/2161](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A32019L2161) added the rule that a price-reduction announcement identifies a prior price based on at least the preceding 30 days, subject to national exceptions. The [Commission's Article 6a guidance](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=uriserv%3AOJ.C_.2021.526.01.0130.01.ENG) also treats different online/physical shops or sales channels separately when determining the prior price. Food Manager is not necessarily the seller, but inaccurate reproduction or a self-calculated “was” price can still mislead users. Counsel should review Italian implementation, the public UI, comparisons, and alert copy.

### Open-data and nutrition licenses

“Open” is not synonymous with “no obligations.” Open Food Facts' ODbL/CC BY-SA layers, GS1 contractual data, institutional food-composition terms, and retailer image rights should remain separate in the source registry. The database architecture must support attribution, field removal, source replacement, and data export if a license ends.

### Personal and health-related data

The grocery prototype needs only account/contact details, saved products, lists, and a coarse selected service area. Precise address should be sent to a retailer locator only when necessary and should not become permanent shared price metadata.

Weight, dietary objectives, allergies, training history, and inferred physiological state can be sensitive, and some uses may constitute health data. The [GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) requires a lawful basis, purpose limitation, data minimization, privacy by design/default, appropriate security, user rights, and—where special-category health data applies—an Article 9 condition. Before Phase 4:

- determine data classification and lawful basis field by field;
- collect only fields used by a current feature;
- obtain explicit consent where required without bundling it into unrelated service use;
- support export, correction, deletion, consent withdrawal, and short retention;
- prevent sensitive values entering analytics/logs;
- perform a DPIA screening and document automated-decision effects;
- avoid medical claims and unsafe allergen guarantees.

### Commercial continuity

For every paid or partnered feed, model total cost by product, store/location, API call, refresh, user, and minimum commitment. Contract for corrections, outages, source loss, change notice, permitted caching, historical retention, derived matching, and termination export. Maintain at least a degraded mode that shows the last observation with its timestamp rather than silently switching scope or source.

## Architecture recommendation

The first version should be a **modular monolith with PostgreSQL and scheduled ingestion jobs**.

```text
Approved retailer/provider connectors
                 |
                 v
       Raw response or evidence record
                 |
          validate + map source fields
                 |
         normalize package/identifiers
                 |
        exact/fuzzy match + review queue
                 |
  Product catalog ---- Retailer listings
                 \      /
             price/offer history
                      |
                 application API
                      |
              responsive web client
```

### Minimal components

- one backend codebase with source, ingestion, catalog, commerce, matching, and user modules;
- PostgreSQL for products, listings, identifiers, locations, observations, match decisions, users, saves, and lists;
- a scheduler plus worker process from the same codebase;
- object storage only if source agreements permit raw HTML/JSON, proofs, or licensed images;
- a basic admin/review interface;
- logs, metrics, alerting, backups, secrets management, and per-source kill switches;
- one web frontend; native mobile apps are unnecessary for the POC.

PostgreSQL can initially handle transactional data, JSON evidence metadata, full-text/trigram candidate search, and scheduled-job state. A separate search engine, time-series database, warehouse, or vector database is not justified until measured load or relevance quality requires it.

### Trade-offs

| Choice | Benefit now | Cost/limit | When to revisit |
|---|---|---|---|
| Modular monolith | Fast changes, one deployment, transactions, easy debugging | Connector failures share a process unless jobs are isolated | Split a connector when runtime/load/reliability measurably conflicts |
| PostgreSQL only | One backup/security model; relational integrity; JSON flexibility | Search/analytics may eventually need tuning | Add search/warehouse after real scale and query evidence |
| Scheduled jobs | Matches daily/periodic source freshness; simple retries | Not real-time | Add queue when independent concurrency/retry isolation is required |
| Append-only observations | Auditability and correct history | More rows/storage | Partition/retention after measured growth |
| Human match review | Protects precision and creates labeled data | Operational effort | Automate categories only after evidence shows safe thresholds |

Microservices, Kafka/event streaming, Kubernetes, separate per-retailer databases, and real-time scraping would increase cost without solving the critical risks: permission, location scoping, GTIN coverage, and correctness.

## Feasibility answers

### 1. Can this product realistically be built?

**Yes, as a narrow and transparent product.** Catalog normalization, observed-price history, saved products, alerts, and shopping lists are ordinary engineering once sources are available. Nationwide, real-time, complete comparison across every chain is not a credible MVP promise. The business is commercially feasible only if at least one sustainable data-rights path is secured.

### 2. Can reliable grocery pricing data be obtained for Italian supermarkets?

**Yes for defined online, service-area, store-flyer, or national-published contexts; not from one complete supported public API.** Public sites can support an internal POC. A production service based solely on scraping would have material stability and legal risk. Reliable national physical-store shelf pricing and stock generally require retailer/provider agreements or commercial scanner data.

### 3. Which retailers appear easiest to integrate?

- **ALDI** is technically easiest for a broad public catalog and published offer prices because server-rendered embedded data and sitemaps are available; exact store price and GTIN coverage are weak.
- **Carrefour** is easiest for rich product details and GTIN-based matching; exact location price requires address/service context and must remain distinct from shelf price.
- **Unes and Pam** look promising for a narrow, location-scoped online service.
- **CoopShop** is unusually promising for structured product/barcode and store metadata, but completing price context and commercial/group authorization is harder.

“Easiest technically” does not mean “approved commercially.”

### 4. Which retailers appear hardest?

- **Conad and Coop as national brands** because cooperatives/local sellers and services fragment coverage; Conad also protects store-selection flows.
- **Lidl** for a full continuous catalog/ordinary prices because public data is primarily offers/flyers and richer Lidl Plus data is account-bound.
- **Esselunga** because the data-rich store-context flow encountered CAPTCHA and robots restrictions.
- **Despar** because of regional fragmentation and an explicitly disallowed internal API path.

### 5. What data can realistically be obtained at store level?

Store directories, selected fulfillment/service context, online product assortment, current/unit price, promotions, and online orderability are realistic for some sources. Store-linked digital flyers are realistic for others. Exact physical shelf price and real-time stock count are usually not public. The application must label online availability and leaflet presence rather than translate them into shelf stock.

### 6. Can EAN/GTIN build cross-retailer product identities?

**Yes, for exact packaged trade items when present and validated.** It is the strongest match key and can join retailer listings with Open Food Facts or GS1 content. It must be nullable and non-primary because several retailers do not expose it, fresh/variable-weight goods behave differently, and bad data exists. Sizes, multipacks, private-label variants, and recipe changes need separate product records and optional family/equivalence relationships.

### 7. What are the biggest technical risks?

1. Maintaining postcode/store/session context without crossing protected flows.
2. Undocumented API/frontend changes, bot protection, tokens, and pagination gaps.
3. Incorrect price scope and promotion semantics.
4. Missing GTINs and false product merges.
5. Incomplete/stale nutrition and label data.
6. Confusing online availability with shelf inventory.
7. Connector maintenance expanding faster than user value.

### 8. What are the biggest legal/commercial risks?

1. Terms prohibiting automation or commercial reuse.
2. EU database rights and repeated/systematic extraction.
3. Lack of rights to redistribute price history, product descriptions, flyers, and images.
4. Trademark/endorsement and misleading-price presentation.
5. ODbL/share-alike and mixed-license database design.
6. Depending on a third-party scraper whose contract does not cover underlying rights.
7. Feed cost, minimum commitments, source termination, and lack of SLA.
8. GDPR and special-category-data obligations when nutrition/training profiles arrive.

### 9. What should the first proof of concept include?

- Carrefour Italia and CoopShop only;
- Open Food Facts as the sole external enrichment source;
- 100–200 packaged grocery listings across 10–20 categories;
- two postcodes/service contexts selected to exercise different fulfillment stores or cooperatives;
- daily observations for 14–28 days, with strict rate limits, cache, honest User-Agent, stop-on-challenge behavior, and no public display;
- fields: source SKU, GTIN, name, brand, package, current/reference/unit price, promotion text/dates, explicit availability, ingredients/nutrition, image URL, source URL, location/channel, and observation time;
- GTIN exact matches plus conservative name/brand/package candidate matches;
- manual verification of price, scope, promotions, availability meaning, and 50–100 matches;
- parallel requests for retailer permission/partner feeds and a quote from GS1 Immagino or a licensed data provider.

### 10. What should explicitly not be built yet?

Do not build meal/recipe generation, nutrition prescriptions, training plans, fitness integrations, auto-purchase, checkout automation, recommendations, price forecasting, national retailer coverage, real-time stock claims, native mobile apps, microservices, Kafka, Kubernetes, or a large notification system. Do not reverse-engineer account-bound mobile APIs or bypass CAPTCHA/WAF controls.

## Recommended first technical experiment

### Hypothesis

A small system can create auditable product cards and location-scoped online price observations from two technically different retailer sources, and GTIN can match a useful subset to Open Food Facts with high precision.

### Design

1. Select two non-sensitive test addresses/postcodes in supported service areas. Do not retain a real participant's precise address.
2. Select 100–200 packaged products across pasta, milk, breakfast, canned goods, beverages, snacks, household, and personal care; exclude variable-weight fresh food initially.
3. For Carrefour, parse public product/category pages and test the permitted address/service flow only until a challenge or terms boundary. Record whether the returned price is generic or assigned-store online.
4. For CoopShop, use the public structured product and store/warehouse responses at minimal volume; attempt store context only through the normal public flow and stop on protection/error. Record cooperative/service scope.
5. Validate exposed GTINs, enrich only those GTINs from Open Food Facts, and retain OFF source/license metadata.
6. Run once daily for 14 days initially; extend to 28 only if source load, behavior, and legal review remain acceptable.
7. Manually check at least 50 price observations, every detected promotion type, and all accepted cross-source matches.

### Measurements

- percent of listings with valid GTIN, pack structure, nutrition, ingredients, and images;
- catalog and price differences between the two selected contexts;
- price/promotion accuracy and staleness;
- request/job success, bytes/requests per useful changed observation, challenge/error rate;
- exact-GTIN and non-GTIN match precision;
- percentage of availability values that truly mean online orderable;
- weekly engineering maintenance time;
- access/display/right status for each field.

### Stop/go criteria

Stop a connector immediately on CAPTCHA/WAF escalation, an explicit prohibition, anomalous load, or unresolved authorization concern. Do not “solve” access controls.

Advance toward an invite-only MVP only if the Phase 1/2 quality gates in [PLAN.md](PLAN.md) are met **and** a credible licensed or explicitly permitted production path exists. If technical quality passes but rights do not, use the results to negotiate a feed or pivot to a flyer/user-contributed/licensed-data product. If rights pass but store-level context is unreliable, narrow the claim to published online or national offers.

## Primary research links

The most decision-relevant sources are linked inline. Additional primary references:

- [Esselunga store-specific flyers](https://www.esselunga.it/it-it/promozioni/volantini.cco.html)
- [Carrefour Italia conditions of sale](https://www.carrefour.it/condizioni-generali-di-vendita.html)
- [Unes conditions of sale](https://www.unes.it/it/condizioni-di-vendita)
- [CoopShop points of sale](https://www.coopshop.it/page/punti-vendita)
- [Conad products and promotions FAQ](https://spesaonline.conad.it/faq-e-supporto/prodotti-e-promozioni)
- [Lidl Plus terms](https://www.lidl.it/c/termini-e-condizioni-lidl-plus/s10057914)
- [ALDI product catalog](https://www.aldi.it/prodotti)
- [Despar store directory and flyers](https://www.despar.it/)
- [Pam a Casa](https://www.pamacasa.pampanorama.it/)
- [Open Food Facts API](https://openfoodfacts.github.io/openfoodfacts-server/api/)
- [Open Prices API](https://prices.openfoodfacts.org/api/docs)
- [GS1 Italy Immagino](https://servizi.gs1it.org/servizi/immagino/)
- [CREA food-composition databases](https://www.crea.gov.it/en/web/alimenti-e-nutrizione/banche-dati)
- [USDA FoodData Central API](https://fdc.nal.usda.gov/api-guide/)
- [EU Database Directive summary](https://eur-lex.europa.eu/legal-content/EN/LSU/?uri=celex%3A31996L0009)
- [GDPR official text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng)
- [Robots Exclusion Protocol, RFC 9309](https://www.rfc-editor.org/rfc/rfc9309.html)
