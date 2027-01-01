# UN Comtrade API: 8 endpoints with pricing and code examples

Call 8 UN Comtrade endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`un-comtrade/data-availability`](../models/un-comtrade/data-availability.md) | Before pulling data: which years/months exist for a reporter, how many records each dataset has, when it was first and last released,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=un-comtrade%2Fdata-availability#inspect) |
| [`un-comtrade/dataset-metadata`](../models/un-comtrade/dataset-metadata.md) | How a reporter's figures for a year were compiled (CIF vs FOB, general vs special trade system, source agency note, revision date) before… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=un-comtrade%2Fdataset-metadata#inspect) |
| [`un-comtrade/mbs-series`](../models/un-comtrade/mbs-series.md) | Headline total imports/exports of a country over time (back to 1946) in one call, rather than summing commodity rows; or the exchange-rate… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=un-comtrade%2Fmbs-series#inspect) |
| [`un-comtrade/recent-releases`](../models/un-comtrade/recent-releases.md) | What was published or revised in the last days, or whether a given country's new annual or monthly data has landed. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=un-comtrade%2Frecent-releases#inspect) |
| [`un-comtrade/reference-codes`](../models/un-comtrade/reference-codes.md) | Resolve a country or product name to the numeric/HS code the other functions need (China -> 156, 'static converters' -> 850440), or list… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=un-comtrade%2Freference-codes#inspect) |
| [`un-comtrade/tariffline-data`](../models/un-comtrade/tariffline-data.md) | Pull national tariff-line trade records and shipment volumes by reporting country code and period, with optional filters for commodity and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=un-comtrade%2Ftariffline-data#inspect) |
| [`un-comtrade/trade-data`](../models/un-comtrade/trade-data.md) | Pull international trade values, net weights, and quantities by reporter country code and time period, with optional partner area and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=un-comtrade%2Ftrade-data#inspect) |
| [`un-comtrade/world-share`](../models/un-comtrade/world-share.md) | How large a reporter is in world goods or services trade in a year or month, and whether its figures for that period are published or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=un-comtrade%2Fworld-share#inspect) |

## Quick start

[Preview `un-comtrade/data-availability` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=un-comtrade%2Fdata-availability) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/data-availability", "reporter_code": "156"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
