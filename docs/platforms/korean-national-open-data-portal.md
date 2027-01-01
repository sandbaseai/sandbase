# Korean National Open Data Portal API: 2 endpoints with pricing and code examples

Call 2 Korean National Open Data Portal endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-go-kr/get-dataset`](../models/data-go-kr/get-dataset.md) | Fetching complete metadata for a Korean open dataset including description, provider, contact department/phone, license, encoding format,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=data-go-kr%2Fget-dataset#inspect) |
| [`data-go-kr/search-datasets`](../models/data-go-kr/search-datasets.md) | Discovering Korean government open datasets, CSV/JSON files, and Open APIs by Korean or English keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=data-go-kr%2Fsearch-datasets#inspect) |

## Quick start

[Preview `data-go-kr/get-dataset` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-go-kr%2Fget-dataset) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-go-kr/get-dataset", "dataset_id": "15043647"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
