# Douyu API: 3 endpoints with pricing and code examples

Call 3 Douyu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`douyu/live-categories`](../models/douyu/live-categories.md) | List Douyu live streaming categories or search for specific categories with a keyword. Returns category codes, display names, image links,… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=douyu%2Flive-categories#inspect) |
| [`douyu/live-rooms`](../models/douyu/live-rooms.md) | List active live streaming rooms within a specific Douyu category using its code, number, or name. | [$0.120063 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=douyu%2Flive-rooms#inspect) |
| [`douyu/room-detail`](../models/douyu/room-detail.md) | Get live stream information for a specific Douyu channel using a room ID or room link. | [$0.001249 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=douyu%2Froom-detail#inspect) |

## Quick start

[Preview `douyu/live-categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=douyu%2Flive-categories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douyu/live-categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
