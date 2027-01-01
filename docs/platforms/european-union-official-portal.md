# European Union Official Portal API: 4 endpoints with pricing and code examples

Call 4 European Union Official Portal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`europa-eu/get-dataset`](../models/europa-eu/get-dataset.md) | Getting distribution formats and access URLs for an EU open dataset discovered via search_datasets. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=europa-eu%2Fget-dataset#inspect) |
| [`europa-eu/list-institutions`](../models/europa-eu/list-institutions.md) | List official EU institutions and agencies by keyword. Retrieve titles, mandates, categories, and profile URLs with page and limit… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=europa-eu%2Flist-institutions#inspect) |
| [`europa-eu/list-news`](../models/europa-eu/list-news.md) | Monitoring official EU policy announcements, legislative proposals, and newsroom stories. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=europa-eu%2Flist-news#inspect) |
| [`europa-eu/search-datasets`](../models/europa-eu/search-datasets.md) | Finding European open government datasets across energy, climate, finance, transport, and public procurement. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=europa-eu%2Fsearch-datasets#inspect) |

## Quick start

[Preview `europa-eu/get-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=europa-eu%2Fget-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "europa-eu/get-dataset", "dataset_id": "p24323"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
