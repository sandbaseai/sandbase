# Banque de France API: 5 endpoints with pricing and code examples

Call 5 Banque de France endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`banque-france-fr/get-publication`](../models/banque-france-fr/get-publication.md) | Reading the full text, tables and PDF downloads of a specific Banque de France publication or statistics page URL or publication slug. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=banque-france-fr%2Fget-publication#inspect) |
| [`banque-france-fr/get-series`](../models/banque-france-fr/get-series.md) | Looking up a known Webstat series key returned by search_series, such as France 10-year Government Bond yields… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=banque-france-fr%2Fget-series#inspect) |
| [`banque-france-fr/list-publications`](../models/banque-france-fr/list-publications.md) | Monitoring recent Banque de France research papers, financial stability reports, and macroeconomic publications. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=banque-france-fr%2Flist-publications#inspect) |
| [`banque-france-fr/list-statistical-reports`](../models/banque-france-fr/list-statistical-reports.md) | Finding downloadable Banque de France statistical report archives (such as national financial accounts, balance of payments, and banking… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=banque-france-fr%2Flist-statistical-reports#inspect) |
| [`banque-france-fr/search-series`](../models/banque-france-fr/search-series.md) | Discovering Webstat series IDs, SDMX series keys, latest observation values, and metadata across French and Eurosystem economic indicators. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=banque-france-fr%2Fsearch-series#inspect) |

## Quick start

[Preview `banque-france-fr/get-publication` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=banque-france-fr%2Fget-publication) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "banque-france-fr/get-publication", "url": "https://www.banque-france.fr/en/publications-and-statistics/publications/how-have-markets-revised-their-perception-war-iran"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
