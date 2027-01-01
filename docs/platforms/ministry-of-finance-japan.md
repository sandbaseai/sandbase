# Ministry of Finance Japan API: 5 endpoints with pricing and code examples

Call 5 Ministry of Finance Japan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mof-go-jp/jgb-yields`](../models/mof-go-jp/jgb-yields.md) | For the JGB yield curve on a date or a daily yield series over a date range. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mof-go-jp%2Fjgb-yields#inspect) |
| [`mof-go-jp/records-get`](../models/mof-go-jp/records-get.md) | Re-read one row returned by `records_list` or `search`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mof-go-jp%2Frecords-get#inspect) |
| [`mof-go-jp/records-list`](../models/mof-go-jp/records-list.md) | Collect the whole list (default 100 rows per page, about 2,900 rows in the asset-freeze file) or one 区分 of it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mof-go-jp%2Frecords-list#inspect) |
| [`mof-go-jp/search`](../models/mof-go-jp/search.md) | Find whether a person or organization appears on the Japanese list by name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mof-go-jp%2Fsearch#inspect) |
| [`mof-go-jp/source-status`](../models/mof-go-jp/source-status.md) | Before a full `records_list` sweep, or to decide whether a stored snapshot is stale: compare `publication_id` and `content_hash`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mof-go-jp%2Fsource-status#inspect) |

## Quick start

[Preview `mof-go-jp/jgb-yields` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mof-go-jp%2Fjgb-yields) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mof-go-jp/jgb-yields"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
