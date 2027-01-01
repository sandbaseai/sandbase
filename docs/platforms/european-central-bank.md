# European Central Bank API: 3 endpoints with pricing and code examples

Call 3 European Central Bank endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ecb/fx-rates`](../models/ecb/fx-rates.md) | Get official European Central Bank reference exchange rates and derived cross rates by currency codes, single dates, or historical date… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecb%2Ffx-rates#inspect) |
| [`ecb/search-dataflows`](../models/ecb/search-dataflows.md) | Finding which ECB dataflow holds a statistic, or which dimension codes make up a series key, before calling series. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecb%2Fsearch-dataflows#inspect) |
| [`ecb/series`](../models/ecb/series.md) | Euro area statistics from the ECB: €STR (EST B.EU000A2X2A25.WT), key ECB interest rates (FM B.U2.EUR.4F.KR.MRR_FR.LEV, DFR, MLFR), HICP… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ecb%2Fseries#inspect) |

## Quick start

[Preview `ecb/fx-rates` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ecb%2Ffx-rates) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ecb/fx-rates", "currencies": ["USD", "JPY"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
