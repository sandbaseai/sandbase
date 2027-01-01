# Funda API: 2 endpoints with pricing and code examples

Call 2 Funda endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`funda-nl/get-listing`](../models/funda-nl/get-listing.md) | When the user pastes a funda.nl listing link, or after search_listings, to read everything Funda posts about one home. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=funda-nl%2Fget-listing#inspect) |
| [`funda-nl/search-listings`](../models/funda-nl/search-listings.md) | To find Dutch homes for sale or rent in a place, monitor new listings, or check recent sales; follow up with get_listing for the full… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=funda-nl%2Fsearch-listings#inspect) |

## Quick start

[Preview `funda-nl/get-listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=funda-nl%2Fget-listing) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "funda-nl/get-listing", "id": "43117443"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
