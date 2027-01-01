# Qasa Swedish rentals API: 3 endpoints with pricing and code examples

Call 3 Qasa Swedish rentals endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`qasa/areas`](../models/qasa/areas.md) | Resolve a Swedish city into the source search area. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=qasa%2Fareas#inspect) |
| [`qasa/rental-listing`](../models/qasa/rental-listing.md) | Read a Swedish rental listing by ID, including rent and service fee, source UTC dates, description, amenities and photos. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=qasa%2Frental-listing#inspect) |
| [`qasa/rental-search`](../models/qasa/rental-search.md) | Search Swedish rental listings by city, SEK monthly cost, rooms, furnishing, pets and contract type; paginated results. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=qasa%2Frental-search#inspect) |

## Quick start

[Preview `qasa/areas` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=qasa%2Fareas) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "qasa/areas", "city": "Stockholm"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
