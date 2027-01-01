# IEA API: 4 endpoints with pricing and code examples

Call 4 IEA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`iea/countries`](../models/iea/countries.md) | IEA country name to ISO3 crosswalk (from api.iea.org/countries) with aggregates flagged: World, OECD Total/Europe/Americas/Asia Oceania,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=iea%2Fcountries#inspect) |
| [`iea/data`](../models/iea/data.md) | Observations from one free IEA dataset for the given countries (ISO3 or IEA names, required, up to 50), optionally filtered by products,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=iea%2Fdata#inspect) |
| [`iea/dataset`](../models/iea/dataset.md) | One dataset's metadata with a live probe of api.iea.org: year_min/year_max actually served, last_updated (MES latest published month or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=iea%2Fdataset#inspect) |
| [`iea/datasets`](../models/iea/datasets.md) | Catalog of IEA datasets: every free CC BY 4.0 dataset served by api.iea.org (energy balances, electricity and heat, oil, gas, CO2 from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=iea%2Fdatasets#inspect) |

## Quick start

[Preview `iea/countries` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=iea%2Fcountries) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "iea/countries"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
