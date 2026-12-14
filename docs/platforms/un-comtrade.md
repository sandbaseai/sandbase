# UN Comtrade API: 8 endpoints with pricing and code examples

Call 8 UN Comtrade endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`un-comtrade/data-availability`](../models/un-comtrade/data-availability.md) | Before pulling data: which years/months exist for a reporter, how many records each dataset has, when it was first and last released,… | about $0.01 per call |
| [`un-comtrade/dataset-metadata`](../models/un-comtrade/dataset-metadata.md) | How a reporter's figures for a year were compiled (CIF vs FOB, general vs special trade system, source agency note, revision date) before… | about $0.01 per call |
| [`un-comtrade/mbs-series`](../models/un-comtrade/mbs-series.md) | Headline total imports/exports of a country over time (back to 1946) in one call, rather than summing commodity rows; or the exchange-rate… | about $0.01 per call |
| [`un-comtrade/recent-releases`](../models/un-comtrade/recent-releases.md) | What was published or revised in the last days, or whether a given country's new annual or monthly data has landed. | about $0.01 per call |
| [`un-comtrade/reference-codes`](../models/un-comtrade/reference-codes.md) | Resolve a country or product name to the numeric/HS code the other functions need (China -> 156, 'static converters' -> 850440), or list… | about $0.01 per call |
| [`un-comtrade/tariffline-data`](../models/un-comtrade/tariffline-data.md) | Which national tariff lines under an HS6 code a reporter traded with a partner in a period, with value, quantity and weight, e.g. | about $0.01 per call |
| [`un-comtrade/trade-data`](../models/un-comtrade/trade-data.md) | Annual or monthly import/export value, net weight and quantity of one HS/SITC/BEC/EBOPS code (or TOTAL, AG2/AG4/AG6 aggregates) for a… | about $0.01 per call |
| [`un-comtrade/world-share`](../models/un-comtrade/world-share.md) | How large a reporter is in world goods or services trade in a year or month, and whether its figures for that period are published or… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/data-availability", "reporter_code": "156"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
