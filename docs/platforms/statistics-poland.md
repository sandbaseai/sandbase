# Statistics Poland API: 4 endpoints with pricing and code examples

Call 4 Statistics Poland endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`stat-gov-pl/get-variable-data`](../models/stat-gov-pl/get-variable-data.md) | Pull Polish territorial statistical time series and yearly observation values by variable ID, with filters for administrative level, year,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stat-gov-pl%2Fget-variable-data#inspect) |
| [`stat-gov-pl/list-news`](../models/stat-gov-pl/list-news.md) | Monitoring latest official statistical publications and press releases from Statistics Poland. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stat-gov-pl%2Flist-news#inspect) |
| [`stat-gov-pl/list-subjects`](../models/stat-gov-pl/list-subjects.md) | Browsing the GUS/BDL statistical taxonomy to discover subject IDs and topic groups. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stat-gov-pl%2Flist-subjects#inspect) |
| [`stat-gov-pl/search-variables`](../models/stat-gov-pl/search-variables.md) | Search the Statistics Poland Local Data Bank for statistical variables by keyword. Get matching variable IDs, names, units, and subject… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=stat-gov-pl%2Fsearch-variables#inspect) |

## Quick start

[Preview `stat-gov-pl/get-variable-data` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=stat-gov-pl%2Fget-variable-data) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stat-gov-pl/get-variable-data", "variable_id": 10}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
