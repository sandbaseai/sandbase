# DoorDash API: 2 endpoints with pricing and code examples

Call 2 DoorDash endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`doordash/search`](../models/doordash/search.md) | Search DoorDash stores and dishes by keyword and delivery address, with store name, rating, delivery fee, ETA and menu items. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=doordash%2Fsearch#inspect) |
| [`doordash/store`](../models/doordash/store.md) | Retrieve store profiles, operating hours, full menus, item pricing, and customer reviews from DoorDash using a store ID. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=doordash%2Fstore#inspect) |

## Quick start

[Preview `doordash/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=doordash%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "doordash/search", "q": "pizza", "address": "Austin, TX"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
