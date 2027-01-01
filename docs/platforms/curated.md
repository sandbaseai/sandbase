# Curated API: 5 endpoints with pricing and code examples

Call 5 Curated endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`curated-design/get-site`](../models/curated-design/get-site.md) | After list_sites, list_shelf_sites or search_sites returned an id, or when the user pastes a curated.design/sites/s/ URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=curated-design%2Fget-site#inspect) |
| [`curated-design/list-filters`](../models/curated-design/list-filters.md) | To pick a `category` for list_sites or a `slug` for list_shelf_sites, or to show what the gallery can be filtered by. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=curated-design%2Flist-filters#inspect) |
| [`curated-design/list-shelf-sites`](../models/curated-design/list-shelf-sites.md) | The public route for the issue's 'filter by style' (dark, minimal, ...) or by tag (saas, ecommerce, ...). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=curated-design%2Flist-shelf-sites#inspect) |
| [`curated-design/list-sites`](../models/curated-design/list-sites.md) | The default listing. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=curated-design%2Flist-sites#inspect) |
| [`curated-design/search-sites`](../models/curated-design/search-sites.md) | Finding a specific featured site by name or topic. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=curated-design%2Fsearch-sites#inspect) |

## Quick start

[Preview `curated-design/get-site` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=curated-design%2Fget-site) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "curated-design/get-site", "id": 44841}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
