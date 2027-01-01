# カーセンサー API: 3 endpoints with pricing and code examples

Call 3 カーセンサー endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`carsensor/get-listing`](../models/carsensor/get-listing.md) | After search_listings, with a listing_id or a pasted /usedcar/detail/{id}/ URL, for full details or the dealer's address and contact number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsensor%2Fget-listing#inspect) |
| [`carsensor/list-models`](../models/carsensor/list-models.md) | To turn a maker or model name into the codes search_listings and get_listing's newest_of_model take. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsensor%2Flist-models#inspect) |
| [`carsensor/search-listings`](../models/carsensor/search-listings.md) | Start here to find used cars for sale in Japan, compare prices for a model, or collect listing ids for get_listing. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=carsensor%2Fsearch-listings#inspect) |

## Quick start

[Preview `carsensor/get-listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=carsensor%2Fget-listing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "carsensor/get-listing", "listing_id": "AU7591364799"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
