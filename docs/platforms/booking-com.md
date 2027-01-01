# Booking.com API: 1 endpoints with pricing and code examples

Call 1 Booking.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`booking/search`](../models/booking/search.md) | Search Booking.com properties by destination and dates, with property name, price, rating, review score, address and photos. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=booking%2Fsearch#inspect) |

## Quick start

[Preview `booking/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=booking%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "booking/search", "q": "Austin"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
