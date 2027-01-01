# iNaturalist API: 3 endpoints with pricing and code examples

Call 3 iNaturalist endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`inaturalist/get-taxon`](../models/inaturalist/get-taxon.md) | Fetch full taxonomy and conservation metadata once you have an iNaturalist taxon id. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=inaturalist%2Fget-taxon#inspect) |
| [`inaturalist/search-observations`](../models/inaturalist/search-observations.md) | Retrieve real-world sightings and geo-located records for a species or search term. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=inaturalist%2Fsearch-observations#inspect) |
| [`inaturalist/search-taxa`](../models/inaturalist/search-taxa.md) | Find an iNaturalist taxon id by species or common name before calling get_taxon or search_observations. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=inaturalist%2Fsearch-taxa#inspect) |

## Quick start

[Preview `inaturalist/get-taxon` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=inaturalist%2Fget-taxon) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "inaturalist/get-taxon", "id": 48662}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
