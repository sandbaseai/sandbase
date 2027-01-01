# QuintoAndar Brazil Real Estate API: 4 endpoints with pricing and code examples

Call 4 QuintoAndar Brazil Real Estate endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`quintoandar-com-br/get-listing`](../models/quintoandar-com-br/get-listing.md) | Inspecting complete pricing, floor/room counts, amenities, address coordinates, and photos for a specific QuintoAndar property. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=quintoandar-com-br%2Fget-listing#inspect) |
| [`quintoandar-com-br/get-market-insights`](../models/quintoandar-com-br/get-market-insights.md) | Analyzing real estate price benchmarks, price distributions, and neighborhood comparisons in Brazilian cities. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=quintoandar-com-br%2Fget-market-insights#inspect) |
| [`quintoandar-com-br/list-cities`](../models/quintoandar-com-br/list-cities.md) | Discovering valid QuintoAndar city slugs before searching rental/sale listings or pulling market insights. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=quintoandar-com-br%2Flist-cities#inspect) |
| [`quintoandar-com-br/search-listings`](../models/quintoandar-com-br/search-listings.md) | Finding apartments, houses, condos, or studios for rent or sale in Brazilian cities and neighborhoods. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=quintoandar-com-br%2Fsearch-listings#inspect) |

## Quick start

[Preview `quintoandar-com-br/get-listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=quintoandar-com-br%2Fget-listing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "quintoandar-com-br/get-listing", "listing_id": "893698455"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
