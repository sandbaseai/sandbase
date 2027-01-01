# Our World in Data API: 4 endpoints with pricing and code examples

Call 4 Our World in Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ourworldindata/get-chart-data`](../models/ourworldindata/get-chart-data.md) | Retrieving actual numeric indicator values over time for one or more countries from an OWID Grapher chart. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ourworldindata%2Fget-chart-data#inspect) |
| [`ourworldindata/get-chart-metadata`](../models/ourworldindata/get-chart-metadata.md) | Checking exact measurement units, timespans, citations, and column definitions for an OWID Grapher chart. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ourworldindata%2Fget-chart-metadata#inspect) |
| [`ourworldindata/search-articles`](../models/ourworldindata/search-articles.md) | Finding OWID research reports, methodology explainers, and topic pages. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ourworldindata%2Fsearch-articles#inspect) |
| [`ourworldindata/search-charts`](../models/ourworldindata/search-charts.md) | Finding the exact Grapher chart slug before retrieving chart metadata or CSV time-series data. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ourworldindata%2Fsearch-charts#inspect) |

## Quick start

[Preview `ourworldindata/get-chart-data` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ourworldindata%2Fget-chart-data) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ourworldindata/get-chart-data", "slug": "annual-co2-emissions-per-country"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
