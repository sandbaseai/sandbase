# FFToday API: 3 endpoints with pricing and code examples

Call 3 FFToday endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fftoday/season-projections`](../models/fftoday/season-projections.md) | Season-long projected totals for drafts or rest-of-season planning. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fftoday%2Fseason-projections#inspect) |
| [`fftoday/weekly-projections`](../models/fftoday/weekly-projections.md) | Projected points and stat lines for a position in one NFL week, in a specific league's scoring. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fftoday%2Fweekly-projections#inspect) |
| [`fftoday/weekly-rankings`](../models/fftoday/weekly-rankings.md) | Weekly start/sit order for a position. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fftoday%2Fweekly-rankings#inspect) |

## Quick start

[Preview `fftoday/season-projections` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fftoday%2Fseason-projections) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fftoday/season-projections", "position": "QB"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
