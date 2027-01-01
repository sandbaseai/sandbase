# Kijiji Canada API: 6 endpoints with pricing and code examples

Call 6 Kijiji Canada endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kijiji-ca/autocomplete`](../models/kijiji-ca/autocomplete.md) | Turn a partial or ambiguous keyword into the phrase and category_id Kijiji itself suggests. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kijiji-ca%2Fautocomplete#inspect) |
| [`kijiji-ca/get-category`](../models/kijiji-ca/get-category.md) | Before filtering by make, body type or similar, or to map canonical values in results to labels. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kijiji-ca%2Fget-category#inspect) |
| [`kijiji-ca/get-listing`](../models/kijiji-ca/get-listing.md) | Verify availability or read the details of a listing found through search_listings, get_similar_listings or get_seller_listings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kijiji-ca%2Fget-listing#inspect) |
| [`kijiji-ca/get-similar-listings`](../models/kijiji-ca/get-similar-listings.md) | Alternatives to a listing you already have. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kijiji-ca%2Fget-similar-listings#inspect) |
| [`kijiji-ca/lookup-location`](../models/kijiji-ca/lookup-location.md) | Get a location_id for search_listings from coordinates, or expand an id seen in results. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kijiji-ca%2Flookup-location#inspect) |
| [`kijiji-ca/search-listings`](../models/kijiji-ca/search-listings.md) | Start here for discovery; take listing ids into get_listing and seller ids into get_seller_listings. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kijiji-ca%2Fsearch-listings#inspect) |

## Quick start

[Preview `kijiji-ca/autocomplete` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kijiji-ca%2Fautocomplete) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kijiji-ca/autocomplete", "query": "honda civ"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
