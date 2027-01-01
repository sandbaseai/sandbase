# Draft Sharks NFL rankings API: 2 endpoints with pricing and code examples

Call 2 Draft Sharks NFL rankings endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`draftsharks/ros-rankings`](../models/draftsharks/ros-rankings.md) | Rest-of-season trade and waiver value for a position. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=draftsharks%2Fros-rankings#inspect) |
| [`draftsharks/weekly-rankings`](../models/draftsharks/weekly-rankings.md) | Weekly start/sit rankings and point projections for a position, for example week 4 half-PPR quarterbacks. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=draftsharks%2Fweekly-rankings#inspect) |

## Quick start

[Preview `draftsharks/ros-rankings` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=draftsharks%2Fros-rankings) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "draftsharks/ros-rankings", "position": "QB"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
