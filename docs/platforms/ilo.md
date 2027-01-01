# ILO API: 3 endpoints with pricing and code examples

Call 3 ILO endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ilo/get-indicator-data`](../models/ilo/get-indicator-data.md) | Pull time-series labour market statistics and demographic breakdowns by indicator ID, with filters for ISO3 country codes and date ranges. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=ilo%2Fget-indicator-data#inspect) |
| [`ilo/list-areas`](../models/ilo/list-areas.md) | List ILOSTAT reference areas, ISO3 codes, geographic regions, and income classifications with optional search query and limit filters. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ilo%2Flist-areas#inspect) |
| [`ilo/search-indicators`](../models/ilo/search-indicators.md) | Discovering ILOSTAT indicator IDs for unemployment, wages, employment, working hours, labour force participation, or occupational safety. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=ilo%2Fsearch-indicators#inspect) |

## Quick start

[Preview `ilo/get-indicator-data` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ilo%2Fget-indicator-data) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ilo/get-indicator-data", "indicator_id": "UNE_DEAP_SEX_AGE_RT_A"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
