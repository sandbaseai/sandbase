# Cars.com API: 2 endpoints with pricing and code examples

Call 2 Cars.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cars/get-listing`](../models/cars/get-listing.md) | After search_listings, to read one vehicle in full. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cars%2Fget-listing#inspect) |
| [`cars/search-listings`](../models/cars/search-listings.md) | To find vehicles for sale on Cars.com near a ZIP code, compare asking prices across dealers, or get listing ids for get_listing. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cars%2Fsearch-listings#inspect) |

## Quick start

[Preview `cars/get-listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cars%2Fget-listing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cars/get-listing", "listing_id": "6cfc00f9-7f79-467e-8ae0-d921b8a464d0"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
