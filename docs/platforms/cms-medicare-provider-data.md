# CMS Medicare Provider Data API: 3 endpoints with pricing and code examples

Call 3 CMS Medicare Provider Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`medicare/get-dataset`](../models/medicare/get-dataset.md) | Get metadata, publication timelines, direct CSV download links, and data dictionary references for a CMS dataset by providing its dataset… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=medicare%2Fget-dataset#inspect) |
| [`medicare/query-rows`](../models/medicare/query-rows.md) | Pull structured Medicare provider rows by dataset ID. Filter, sort, and paginate records for facility ratings, quality metrics, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=medicare%2Fquery-rows#inspect) |
| [`medicare/search-datasets`](../models/medicare/search-datasets.md) | Discovering Medicare provider quality, hospital, nursing home, home health, hospice, dialysis, and clinician dataset IDs and download links. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=medicare%2Fsearch-datasets#inspect) |

## Quick start

[Preview `medicare/get-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=medicare%2Fget-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medicare/get-dataset", "dataset_id": "xubh-q36u"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
