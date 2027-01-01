# Marktplaats API: 2 endpoints with pricing and code examples

Call 2 Marktplaats endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`marktplaats-nl/listing`](../models/marktplaats-nl/listing.md) | Details of one classified found with search or pasted as a marktplaats.nl/v/... | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marktplaats-nl%2Flisting#inspect) |
| [`marktplaats-nl/search`](../models/marktplaats-nl/search.md) | Finding second-hand or new items for sale in the Netherlands: call with a query, then narrow with category_id/subcategory_id from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=marktplaats-nl%2Fsearch#inspect) |

## Quick start

[Preview `marktplaats-nl/listing` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=marktplaats-nl%2Flisting) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "marktplaats-nl/listing", "listing_id": "m1276819345"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
