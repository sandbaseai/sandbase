# Reserve Bank of Australia API: 3 endpoints with pricing and code examples

Call 3 Reserve Bank of Australia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rba-gov-au/get-page`](../models/rba-gov-au/get-page.md) | Reading the full text of a specific RBA media release, monetary policy decision, or speech. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=rba-gov-au%2Fget-page#inspect) |
| [`rba-gov-au/get-statistical-table`](../models/rba-gov-au/get-statistical-table.md) | Reading structured RBA macroeconomic time-series data such as the Australian cash rate target, money market yields, or AUD exchange rates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=rba-gov-au%2Fget-statistical-table#inspect) |
| [`rba-gov-au/list-feed`](../models/rba-gov-au/list-feed.md) | Monitoring latest RBA media releases, monetary policy statements, speeches, or statistical updates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=rba-gov-au%2Flist-feed#inspect) |

## Quick start

[Preview `rba-gov-au/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rba-gov-au%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rba-gov-au/get-page", "url": "https://www.rba.gov.au/media-releases/2026/mr-26-35.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
