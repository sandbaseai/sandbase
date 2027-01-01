# Column API: 5 endpoints with pricing and code examples

Call 5 Column endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`api-column-us/facets`](../models/api-column-us/facets.md) | To enumerate states, notice types, papers or counties before segmenting. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-column-us%2Ffacets#inspect) |
| [`api-column-us/records-get`](../models/api-column-us/records-get.md) | Re-read one record seen in records_list or search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-column-us%2Frecords-get#inspect) |
| [`api-column-us/records-list`](../models/api-column-us/records-list.md) | A complete snapshot of a segment for a downstream combiner. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-column-us%2Frecords-list#inspect) |
| [`api-column-us/search`](../models/api-column-us/search.md) | Ad-hoc questions (`cadastral` notices in Montana, newest RFPs this month). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-column-us%2Fsearch#inspect) |
| [`api-column-us/source-status`](../models/api-column-us/source-status.md) | Before or between records_list sweeps, to see whether the segment changed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=api-column-us%2Fsource-status#inspect) |

## Quick start

[Preview `api-column-us/facets` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=api-column-us%2Ffacets) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "api-column-us/facets", "facet": "noticetype"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
