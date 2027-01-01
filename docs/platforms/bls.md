# BLS API: 10 endpoints with pricing and code examples

Call 10 BLS endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bls/bls-cpi`](../models/bls/bls-cpi.md) | A direct inflation lookup by category; for other CPI items or percent changes use bls_series_search on survey cu and bls_series. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fbls-cpi#inspect) |
| [`bls/bls-series`](../models/bls/bls-series.md) | Retrieving the numbers once the series ids are known (from bls_top_picks, bls_series_search or the id conventions). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fbls-series#inspect) |
| [`bls/bls-series-detail`](../models/bls/bls-series-detail.md) | To learn what a series id means (its labels) without an API key, or to read history older than the API's 10-year window. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fbls-series-detail#inspect) |
| [`bls/bls-series-search`](../models/bls/bls-series-search.md) | Free-text series discovery (the site's own Data Finder is reCAPTCHA-gated). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fbls-series-search#inspect) |
| [`bls/bls-surveys`](../models/bls/bls-surveys.md) | To learn which survey abbreviation covers a topic (CU consumer prices, LA local unemployment, CE payroll employment, SM state employment,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fbls-surveys#inspect) |
| [`bls/bls-top-picks`](../models/bls/bls-top-picks.md) | The cheapest way to find well-known series ids for a survey before calling bls_series; use bls_series_search for anything not in the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fbls-top-picks#inspect) |
| [`bls/bls-unemployment-rate`](../models/bls/bls-unemployment-rate.md) | A direct answer to 'what is the unemployment rate in X'; the resolved series id is returned for follow-up calls. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fbls-unemployment-rate#inspect) |
| [`bls/qcew-get`](../models/bls/qcew-get.md) | For one establishment/employment/wage cell such as Gallatin County, private ownership, all industries, 2026 Q1, with its location… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fqcew-get#inspect) |
| [`bls/qcew-list`](../models/bls/qcew-list.md) | To collect a county, state, MSA or national employment and wage table (area slice), one industry across every area (industry slice), or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fqcew-list#inspect) |
| [`bls/qcew-status`](../models/bls/qcew-status.md) | Before a qcew_list crawl, to learn the newest quarter and annual year and to detect a re-publication (BLS revises prior quarters at every… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bls%2Fqcew-status#inspect) |

## Quick start

[Preview `bls/bls-cpi` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bls%2Fbls-cpi) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bls/bls-cpi", "category": "all_items"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
