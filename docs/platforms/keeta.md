# Keeta API: 1 endpoints with pricing and code examples

Call 1 Keeta endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`keeta/restaurants`](../models/keeta/restaurants.md) | List restaurants and shops offering delivery on Keeta across supported regions by address coordinates or city center. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=keeta%2Frestaurants#inspect) |

## Quick start

[Preview `keeta/restaurants` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=keeta%2Frestaurants) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "keeta/restaurants"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
