# OpenRent API: 4 endpoints with pricing and code examples

Call 4 OpenRent endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`openrent-co-uk/get-featured-listings`](../models/openrent-co-uk/get-featured-listings.md) | Browsing recently highlighted UK rental listings on OpenRent across major cities. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openrent-co-uk%2Fget-featured-listings#inspect) |
| [`openrent-co-uk/get-listing`](../models/openrent-co-uk/get-listing.md) | Checking live rent, availability (let agreed status), bedrooms, furnishing, and summary for a known OpenRent property ID or URL. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=openrent-co-uk%2Fget-listing#inspect) |
| [`openrent-co-uk/list-locations`](../models/openrent-co-uk/list-locations.md) | Discovering valid UK city/area slugs and category search URLs covered by OpenRent. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=openrent-co-uk%2Flist-locations#inspect) |
| [`openrent-co-uk/search-listings`](../models/openrent-co-uk/search-listings.md) | Finding available flats, houses, studios, or rooms to rent across UK cities and postcode districts on OpenRent. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=openrent-co-uk%2Fsearch-listings#inspect) |

## Quick start

[Preview `openrent-co-uk/get-featured-listings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=openrent-co-uk%2Fget-featured-listings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openrent-co-uk/get-featured-listings"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
