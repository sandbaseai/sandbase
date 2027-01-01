# CBS Sports API: 3 endpoints with pricing and code examples

Call 3 CBS Sports endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`cbssports/projections`](../models/cbssports/projections.md) | This week's or next week's projected points and stat lines for a football position, rest-of-season projections, or NBA fantasy basketball… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cbssports%2Fprojections#inspect) |
| [`cbssports/rankings`](../models/cbssports/rankings.md) | Start/sit rankings for a football position this week, football draft rankings, or NBA fantasy basketball roto rankings by position. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cbssports%2Frankings#inspect) |
| [`cbssports/stats`](../models/cbssports/stats.md) | Actual fantasy production: last week's football scores, this season to date, a past season's totals, or recent NBA fantasy basketball form. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=cbssports%2Fstats#inspect) |

## Quick start

[Preview `cbssports/projections` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=cbssports%2Fprojections) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cbssports/projections", "position": "QB"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
