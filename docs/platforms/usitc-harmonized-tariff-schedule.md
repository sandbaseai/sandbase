# USITC Harmonized Tariff Schedule API: 4 endpoints with pricing and code examples

Call 4 USITC Harmonized Tariff Schedule endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hts-usitc/records-get`](../models/hts-usitc/records-get.md) | Look up the description, units and duty rates of one HTS number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hts-usitc%2Frecords-get#inspect) |
| [`hts-usitc/records-list`](../models/hts-usitc/records-list.md) | Full collection of the schedule: start with no cursor (chapter 01) or at a chapter, follow `next_cursor` until it is null. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hts-usitc%2Frecords-list#inspect) |
| [`hts-usitc/search`](../models/hts-usitc/search.md) | Find candidate HTS numbers for an article by keyword, then `records_get` for the row in its heading context. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hts-usitc%2Fsearch#inspect) |
| [`hts-usitc/source-status`](../models/hts-usitc/source-status.md) | Before or between `records_list` pages to learn the current revision, or to detect that the schedule moved to a new revision. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=hts-usitc%2Fsource-status#inspect) |

## Quick start

[Preview `hts-usitc/records-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hts-usitc%2Frecords-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hts-usitc/records-get", "htsno": "8541.43.00.10"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
