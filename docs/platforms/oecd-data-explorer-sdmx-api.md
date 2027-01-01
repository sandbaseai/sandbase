# OECD Data Explorer SDMX API API: 4 endpoints with pricing and code examples

Call 4 OECD Data Explorer SDMX API endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sdmx-oecd/codelist-get`](../models/sdmx-oecd/codelist-get.md) | To label codes seen in records (SECTOR S1311 = Central government, STANDARD_REVENUE T_1100 = Taxes on income, profits and capital gains of… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sdmx-oecd%2Fcodelist-get#inspect) |
| [`sdmx-oecd/dataflows-list`](../models/sdmx-oecd/dataflows-list.md) | Start here to find a dataflow_ref such as OECD.CTP.TPS:DSD_REV_COMP_OECD@DF_RSOECD(2.0) (Revenue Statistics) or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sdmx-oecd%2Fdataflows-list#inspect) |
| [`sdmx-oecd/records-list`](../models/sdmx-oecd/records-list.md) | Get OECD numbers for a country and period: G20 or national quarterly exports/imports (DF_IMTS, DF_BOP), tax revenue as % of GDP… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sdmx-oecd%2Frecords-list#inspect) |
| [`sdmx-oecd/source-status`](../models/sdmx-oecd/source-status.md) | Before or between records_list pulls: compare `version` and `obs_count` (or `content_hash`) with the last pull to know whether the segment… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sdmx-oecd%2Fsource-status#inspect) |

## Quick start

[Preview `sdmx-oecd/codelist-get` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sdmx-oecd%2Fcodelist-get) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sdmx-oecd/codelist-get", "agency": "OECD", "id": "CL_SECTOR"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
