# Data USA API: 4 endpoints with pricing and code examples

Call 4 Data USA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`datausa/list-cubes`](../models/datausa/list-cubes.md) | Discovering cube names, dimension names, and measure names before running query_data. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=datausa%2Flist-cubes#inspect) |
| [`datausa/list-members`](../models/datausa/list-members.md) | Looking up valid member keys to pass in include filters for query_data. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=datausa%2Flist-members#inspect) |
| [`datausa/query-data`](../models/datausa/query-data.md) | Fetching structured time-series or cross-sectional Census, ACS, BLS, or NCES statistics from Data USA. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=datausa%2Fquery-data#inspect) |
| [`datausa/search-profiles`](../models/datausa/search-profiles.md) | Finding Data USA entity IDs, slugs, and profile URLs for US locations, industries, occupations, or universities. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=datausa%2Fsearch-profiles#inspect) |

## Quick start

[Preview `datausa/list-cubes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=datausa%2Flist-cubes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "datausa/list-cubes"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
