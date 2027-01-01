# GetYourGuide API: 3 endpoints with pricing and code examples

Call 3 GetYourGuide endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`getyourguide/activity`](../models/getyourguide/activity.md) | Checking a rating or review count, whether transport, tickets or food is included, or the category names and languages that availability… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=getyourguide%2Factivity#inspect) |
| [`getyourguide/availability`](../models/getyourguide/availability.md) | A price, start time or meeting point for a specific date and group. | [variable (reference: $0.006)](https://sandbaseai.github.io/cli/?model=getyourguide%2Favailability#inspect) |
| [`getyourguide/search`](../models/getyourguide/search.md) | Finding tours, tickets, day trips and transfers, or listing one supplier's or destination's activities. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=getyourguide%2Fsearch#inspect) |

## Quick start

[Preview `getyourguide/activity` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=getyourguide%2Factivity) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "getyourguide/activity", "activity_id": 195566}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
