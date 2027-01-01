# Shenzhen Stock Exchange API: 4 endpoints with pricing and code examples

Call 4 Shenzhen Stock Exchange endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`szse-cn/get-market-overview`](../models/szse-cn/get-market-overview.md) | Getting a daily snapshot of the Shenzhen Stock Exchange market summary and benchmark index levels. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=szse-cn%2Fget-market-overview#inspect) |
| [`szse-cn/list-indices`](../models/szse-cn/list-indices.md) | Discovering official Shenzhen Stock Exchange index codes and metadata. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=szse-cn%2Flist-indices#inspect) |
| [`szse-cn/list-stocks`](../models/szse-cn/list-stocks.md) | Looking up Shenzhen-listed A-share equities by 6-digit stock code, company short name, or browsing the SZSE stock directory. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=szse-cn%2Flist-stocks#inspect) |
| [`szse-cn/search-announcements`](../models/szse-cn/search-announcements.md) | Retrieving official SZSE corporate filings, annual/quarterly reports, board resolutions, and material announcements for Shenzhen-listed… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=szse-cn%2Fsearch-announcements#inspect) |

## Quick start

[Preview `szse-cn/get-market-overview` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=szse-cn%2Fget-market-overview) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "szse-cn/get-market-overview"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
