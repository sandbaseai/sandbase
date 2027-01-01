# StartWho API: 5 endpoints with pricing and code examples

Call 5 StartWho endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`startwho/injury-report`](../models/startwho/injury-report.md) | Who is hurt before setting a lineup. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=startwho%2Finjury-report#inspect) |
| [`startwho/projections`](../models/startwho/projections.md) | Start/sit decisions from betting lines: this week's projected points and the props behind them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=startwho%2Fprojections#inspect) |
| [`startwho/ros-projections`](../models/startwho/ros-projections.md) | In-season rankings for trades and waivers. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=startwho%2Fros-projections#inspect) |
| [`startwho/season-projections`](../models/startwho/season-projections.md) | Season-long rankings for drafts or trades. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=startwho%2Fseason-projections#inspect) |
| [`startwho/weekly-results`](../models/startwho/weekly-results.md) | Checking how projections held up, or a week's actual fantasy scores. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=startwho%2Fweekly-results#inspect) |

## Quick start

[Preview `startwho/injury-report` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=startwho%2Finjury-report) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "startwho/injury-report", "position": "QB"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
