# Deutsche Bundesbank Statistics & API: 4 endpoints with pricing and code examples

Call 4 Deutsche Bundesbank Statistics & endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bundesbank-de/get-exchange-rates`](../models/bundesbank-de/get-exchange-rates.md) | Getting official daily EUR reference exchange rates published by the Deutsche Bundesbank / ECB without manually constructing SDMX keys. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bundesbank-de%2Fget-exchange-rates#inspect) |
| [`bundesbank-de/get-series`](../models/bundesbank-de/get-series.md) | Retrieving historical or latest observations for any Bundesbank statistical time series (exchange rates, German Bund yields, interest… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bundesbank-de%2Fget-series#inspect) |
| [`bundesbank-de/list-dataflows`](../models/bundesbank-de/list-dataflows.md) | Discovering Bundesbank statistical dataset IDs (such as BBEX3 for exchange rates, BBSSY/BBSIS for bond yields, BBBK1 for banking… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bundesbank-de%2Flist-dataflows#inspect) |
| [`bundesbank-de/list-publications`](../models/bundesbank-de/list-publications.md) | Tracking recent Deutsche Bundesbank monetary policy announcements, monthly report topics, executive speeches, research discussion papers,… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=bundesbank-de%2Flist-publications#inspect) |

## Quick start

[Preview `bundesbank-de/get-exchange-rates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bundesbank-de%2Fget-exchange-rates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bundesbank-de/get-exchange-rates"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
