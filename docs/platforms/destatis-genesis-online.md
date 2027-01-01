# Destatis GENESIS-Online API: 5 endpoints with pricing and code examples

Call 5 Destatis GENESIS-Online endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`destatis-de/latest-releases`](../models/destatis-de/latest-releases.md) | Track recent Destatis data publications, changed statistics, and new tables. Filter records by statistic code or release type with an… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=destatis-de%2Flatest-releases#inspect) |
| [`destatis-de/list-statistics`](../models/destatis-de/list-statistics.md) | Discover what Destatis posts without a search term: category 61 = prices, 611 = consumer prices, 12 = population, 4 = economic sectors. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=destatis-de%2Flist-statistics#inspect) |
| [`destatis-de/search-statistics`](../models/destatis-de/search-statistics.md) | Start here with a topic (Verbraucherpreisindex, consumer price, Miete, Bevölkerung) to find statistic codes and table codes; then call… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=destatis-de%2Fsearch-statistics#inspect) |
| [`destatis-de/statistic`](../models/destatis-de/statistic.md) | Get metadata, bilingual names, table counts, and associated data tables by EVAS statistic code, with optional methodological descriptions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=destatis-de%2Fstatistic#inspect) |
| [`destatis-de/table-data`](../models/destatis-de/table-data.md) | Pull statistical data cells, variable definitions, and quality status symbols by table code with optional dimension filters and pagination… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=destatis-de%2Ftable-data#inspect) |

## Quick start

[Preview `destatis-de/latest-releases` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=destatis-de%2Flatest-releases) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "destatis-de/latest-releases"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
