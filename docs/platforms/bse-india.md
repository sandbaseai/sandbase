# BSE India API: 9 endpoints with pricing and code examples

Call 9 BSE India endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bseindia/get-company-results`](../models/bseindia/get-company-results.md) | Headline results for a company, or the detailed P&L lines of one filed quarter (qtrid from list_financial_results or get_shareholding). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Fget-company-results#inspect) |
| [`bseindia/get-corporate-actions`](../models/bseindia/get-corporate-actions.md) | Dividend history, upcoming board meetings or annual report links for a scrip. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Fget-corporate-actions#inspect) |
| [`bseindia/get-price-history`](../models/bseindia/get-price-history.md) | Past prices and volumes for a scrip between two dates. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Fget-price-history#inspect) |
| [`bseindia/get-quote`](../models/bseindia/get-quote.md) | You have a scrip code and need the current quote, identity or fundamentals of a listed equity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Fget-quote#inspect) |
| [`bseindia/get-shareholding`](../models/bseindia/get-shareholding.md) | Promoter vs public holding of a company and the quarter ids BSE uses for it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Fget-shareholding#inspect) |
| [`bseindia/list-announcements`](../models/bseindia/list-announcements.md) | Filings for one company over a period, or everything filed on a given day. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Flist-announcements#inspect) |
| [`bseindia/list-financial-results`](../models/bseindia/list-financial-results.md) | Which companies filed quarterly/annual results recently, or the result filings of one company with their quarter ids for… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Flist-financial-results#inspect) |
| [`bseindia/list-indices`](../models/bseindia/list-indices.md) | Current level of SENSEX or any other BSE index, or the list of index names and codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Flist-indices#inspect) |
| [`bseindia/search-securities`](../models/bseindia/search-securities.md) | Start here to resolve a company name or ticker to a 6-digit scrip code; every other function needs one. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=bseindia%2Fsearch-securities#inspect) |

## Quick start

[Preview `bseindia/get-company-results` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bseindia%2Fget-company-results) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bseindia/get-company-results", "scripcode": "500325"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
