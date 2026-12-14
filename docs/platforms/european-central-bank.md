# European Central Bank API: 3 endpoints with pricing and code examples

Call 3 European Central Bank endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`ecb/fx-rates`](../models/ecb/fx-rates.md) | Official ECB EUR exchange rates (e.g. | about $0.01 per call |
| [`ecb/search-dataflows`](../models/ecb/search-dataflows.md) | Finding which ECB dataflow holds a statistic, or which dimension codes make up a series key, before calling series. | about $0.01 per call |
| [`ecb/series`](../models/ecb/series.md) | Euro area statistics from the ECB: €STR (EST B.EU000A2X2A25.WT), key ECB interest rates (FM B.U2.EUR.4F.KR.MRR_FR.LEV, DFR, MLFR), HICP… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ecb/fx-rates"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
