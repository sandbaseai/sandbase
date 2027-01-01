# Zumper API: 5 endpoints with pricing and code examples

Call 5 Zumper endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zumper/market`](../models/zumper/market.md) | Median rent and trends for a city or neighborhood by name slug; use `trend` for the monthly series and `markets` to find slugs. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zumper%2Fmarket#inspect) |
| [`zumper/markets`](../models/zumper/markets.md) | First step: turn a place name into the `slug` that `market` and `trend` take, or list all covered markets. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zumper%2Fmarkets#inspect) |
| [`zumper/metro-report`](../models/zumper/metro-report.md) | Metro-level rankings of cities by one-bedroom rent; `market` for a single city's statistics. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zumper%2Fmetro-report#inspect) |
| [`zumper/national-report`](../models/zumper/national-report.md) | Cross-city ranking of US rents; `market` for one city, `metro_report` for a metro's city ranking. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zumper%2Fnational-report#inspect) |
| [`zumper/trend`](../models/zumper/trend.md) | Rent trend history / chart data for a market; `market` for the current statistics. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zumper%2Ftrend#inspect) |

## Quick start

[Preview `zumper/market` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zumper%2Fmarket) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zumper/market", "slug": "alameda-ca"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
