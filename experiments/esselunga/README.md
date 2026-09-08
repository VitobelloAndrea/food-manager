# Esselunga feasibility spike

This directory contains the isolated Step 0.1 research probe. It is not a production connector. The default replay is deterministic, uses only the synthetic minimized fixture under `fixtures/`, and performs no network access.

## Safe commands

```powershell
python experiments/esselunga/probe.py --help
python experiments/esselunga/probe.py --offline
```

Live mode is manually gated and limited to one implementation invocation by the frozen prompt. It refuses before creating an HTTP transport unless the exact environment value is present. The CLI enforces a maximum of 25 sequential GET requests, a minimum two-second interval, an honest fixed User-Agent, robots evaluation before discovery, Esselunga-owned HTTPS hosts only, and an immediate no-retry stop on denial, challenge, protected redirect, robots disallow, abnormal response, or budget exhaustion.

Discovery has three explicit internal caps: at most 3 static-asset requests, at most 25 non-static page requests (still subordinate to the 25-request total invocation ceiling), and at most 20 accepted candidates. Static assets are ordered by relevance: the first-party application bundle is preferred, while well-known vendor libraries (`angular`, `hammer`, `jquery`, `remodal`, `slick`, and `swiper`) and `libs/`-style paths are de-prioritized. The machine-readable manifest records these caps, their actual counts, requests used versus authorized, skipped/remaining targets, the run termination condition, and context indicators for every request including redirect hops.

Robots user-agent groups are matched case-insensitively by the exact `FoodManagerPersonalResearch` product token or an identifying prefix beginning with `FoodManager`; the longest matching token wins, with fallback to `*` when none matches. Unrelated substring-colliding groups such as `food`, `man`, `search`, `personal`, or `research` cannot suppress the wildcard group.

```powershell
$env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA = '1'
python experiments/esselunga/probe.py --live --max-requests 25 --output-root .local/esselunga-step-00-01-02
Remove-Item Env:FOOD_MANAGER_RUN_LIVE_ESSELUNGA
```

Live bodies, the evidence manifest, and parsed candidates remain below `.local/`, which is gitignored. The manifest stores sanitized URLs (scheme, host, and path only), response/evidence metadata, and hashes; it never stores request/response headers, cookies, tokens, session identifiers, query values, or address input. The transport itself receives only the sanitized URL, so the probe never emits a query string; query-scoped robots directives are therefore vacuous for this intentionally query-free probe. This invariant is covered offline. No account, address, postcode, POST, browser automation, proxy, or third-party service is used.

The parser contract keeps source identity, observed UTC time, explicit online scope, decimal-safe positive EUR price, and field-level presence/provenance. Missing optional fields remain null. A page's existence is never treated as availability, and online availability is only populated from an explicit source field.
