# REALTOR.ca API: 3 endpoints with pricing and code examples

Call 3 REALTOR.ca endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`realtor-ca/get-listing`](../models/realtor-ca/get-listing.md) | After search_listings (or from a pasted REALTOR.ca listing URL) to read the full description, the Property Summary / Building / Land… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=realtor-ca%2Fget-listing#inspect) |
| [`realtor-ca/resolve-location`](../models/realtor-ca/resolve-location.md) | Before search_listings when you need the GeoId or the viewport of a city, neighbourhood or region, or to disambiguate a place name. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=realtor-ca%2Fresolve-location#inspect) |
| [`realtor-ca/search-listings`](../models/realtor-ca/search-listings.md) | Discovery of Canadian for-sale or rental listings by city, neighbourhood, map area or MLS number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=realtor-ca%2Fsearch-listings#inspect) |

## Quick start

[Preview `realtor-ca/get-listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=realtor-ca%2Fget-listing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "realtor-ca/get-listing", "listing_id": "30465446"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
