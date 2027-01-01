# IMF Data API: 4 endpoints with pricing and code examples

Call 4 IMF Data endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`data-imf/data`](../models/data-imf/data.md) | Retrieve observations from any IMF dataflow (BOP current account, ER exchange rates, IL reserves, IMTS bilateral trade, CPI, GFS, FM, WEO)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-imf%2Fdata#inspect) |
| [`data-imf/dataflows`](../models/data-imf/dataflows.md) | List IMF Data portal dataflows (WEO, BOP, ER, IMTS, CPI, GFS_*, FM and 200+ more, including frozen vintages) filtered by a free-text query… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-imf%2Fdataflows#inspect) |
| [`data-imf/structure`](../models/data-imf/structure.md) | Describe one dataflow: its dimensions in SDMX key order, the concept/codelist each one uses, the codes that currently carry data,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-imf%2Fstructure#inspect) |
| [`data-imf/weo`](../models/data-imf/weo.md) | World Economic Outlook observations for one edition (`latest` is the current unversioned WEO; a month such as 2026-10, 2026-04, 2025-10,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=data-imf%2Fweo#inspect) |

## Quick start

[Preview `data-imf/data` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=data-imf%2Fdata) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-imf/data", "dataflow_id": "IMF.STA:ER"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
