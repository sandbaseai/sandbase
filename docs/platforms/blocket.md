# Blocket API: 4 endpoints with pricing and code examples

Call 4 Blocket endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`blocket-se/filter-values`](../models/blocket-se/filter-values.md) | Before a search that needs a code you do not have. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=blocket-se%2Ffilter-values#inspect) |
| [`blocket-se/listing`](../models/blocket-se/listing.md) | Checking one listing found with a search or pasted as a blocket.se link: is it still available, and its price, description, photos,… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=blocket-se%2Flisting#inspect) |
| [`blocket-se/search-cars`](../models/blocket-se/search-cars.md) | Finding or pricing used, new or leased cars and vans in Sweden. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=blocket-se%2Fsearch-cars#inspect) |
| [`blocket-se/search-goods`](../models/blocket-se/search-goods.md) | Finding or pricing used goods in Sweden: computers, electronics, furniture, wheels and car parts, sports gear, clothes, collectibles. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=blocket-se%2Fsearch-goods#inspect) |

## Quick start

[Preview `blocket-se/filter-values` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=blocket-se%2Ffilter-values) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "blocket-se/filter-values", "filter": "locations"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
