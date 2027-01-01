# Realtor.com API: 3 endpoints with pricing and code examples

Call 3 Realtor.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`realtor/listing-search`](../models/realtor/listing-search.md) | Search real estate listings on Realtor.com by location with optional filters for price, beds, baths, and property type. Returns normalized… | [variable (reference: $0.042)](https://sandbaseai.github.io/cli/?model=realtor%2Flisting-search#inspect) |
| [`realtor/property`](../models/realtor/property.md) | Get a Realtor.com property by listing URL with price, history, beds, baths, size, lot, year built, schools, agent and photos. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=realtor%2Fproperty#inspect) |
| [`realtor/search`](../models/realtor/search.md) | Get Realtor.com listings from a search results URL with address, price, beds, baths, size, status and listing link. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=realtor%2Fsearch#inspect) |

## Quick start

[Preview `realtor/listing-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=realtor%2Flisting-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "realtor/listing-search", "location": "Austin, TX"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
