# UN Comtrade Trade Data API: pricing, parameters and code examples

`un-comtrade/trade-data` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Annual or monthly import/export value, net weight and quantity of one HS/SITC/BEC/EBOPS code (or TOTAL, AG2/AG4/AG6 aggregates) for a reporter, optionally broken down by partner, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/trade-data", "period": "2012", "reporter_code": "156"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/trade-data', {'period': '2012', 'reporter_code': '156'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/trade-data", {
  "period": "2012",
  "reporter_code": "156"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/trade-data", sandbase.Params{
	"period": "2012",
	"reporter_code": "156",
})
```

Same call via the path form: `POST /v1/api/un-comtrade/trade-data` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string | yes | Period(s): YYYY (annual) or YYYYMM (monthly); a comma-separated list and/or inclusive ranges (2012-2019, 201901-201906). At most 12 periods after expansion; each costs one upstream request. Pattern:…  |
| `cmd_code` | string |  | One commodity code: TOTAL, an HS/SITC/BEC/EBOPS code at any level (85, 8504, 850440), or an aggregate alias AG2/AG4/AG6 for every code at that digit level. Default TOTAL. Pattern: ^[A-Za-z0-9]{1,12}$.  |
| `flow_code` | string |  | Trade flow code(s), comma-separated: M import, X export, RM re-import, RX re-export, MIP/XIP/MOP/XOP/MIF/XIF/DX/FM sub-flows. Omit for every flow. Pattern: ^[A-Za-z]{1,3}(,[A-Za-z]{1,3})*$.  |
| `freq_code` | string |  | Frequency: A annual (period YYYY), M monthly (period YYYYMM).  |
| `type_code` | string |  | Type of trade: C commodities (goods), S services.  |
| `include_desc` | boolean |  | Ask the API for description and ISO columns (reporter_desc, partner_iso, cmd_desc ...). When false those come back null.  |
| `partner_code` | string |  | Partner area code(s), comma-separated. 0 is World (the reporter's total); omit for a breakdown by every partner. Look codes up with reference_codes table=partnerAreas. Pattern: ^\d{1,4}(,\d{1,4})*$.  |
| `reporter_code` | string | yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$.  |
| `classification` | string |  | Product classification in the URL path: HS (as reported, any HS edition), H0-H6 (a specific HS edition), S1-S4 (SITC), BE/BE5 (BEC), EB/EB10/EB02/EBS (EBOPS, services).  |

## Details

This API retrieves international merchandise and services trade data from UN Comtrade, including trade values, weights, and quantities. Requests require at least a reporter country code and a time period, with optional filters for commodity code, partner area, and trade flow. All values are reported in USD as published.

### Use cases

- Tracking annual import values into China across all trading partners for a specific year.
- Measuring bilateral export flows and net product weight between two countries for an HS-6 commodity code.
- Analyzing monthly changes in national goods and services imports using aggregate commodity codes.
- Monitoring long-term trade balance trends for a specific reporter using a multi-year period range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/trade-data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"period": "2012", "reporter_code": "156"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `classification` | string | No | Product classification in the URL path: HS (as reported, any HS edition), H0-H6 (a specific HS edition), S1-S4 (SITC), BE/BE5 (BEC), EB/EB10/EB02/EBS (EBOPS, services). |
| `cmd_code` | string | No | One commodity code: TOTAL, an HS/SITC/BEC/EBOPS code at any level (85, 8504, 850440), or an aggregate alias AG2/AG4/AG6 for every code at that digit level. Default TOTAL. Pattern: ^[A-Za-z0-9]{1,12}$. |
| `flow_code` | string | No | Trade flow code(s), comma-separated: M import, X export, RM re-import, RX re-export, MIP/XIP/MOP/XOP/MIF/XIF/DX/FM sub-flows. Omit for every flow. Pattern: ^[A-Za-z]{1,3}(,[A-Za-z]{1,3})*$. |
| `freq_code` | string | No | Frequency: A annual (period YYYY), M monthly (period YYYYMM). |
| `include_desc` | boolean | No | Ask the API for description and ISO columns (reporter_desc, partner_iso, cmd_desc ...). When false those come back null. |
| `partner_code` | string | No | Partner area code(s), comma-separated. 0 is World (the reporter's total); omit for a breakdown by every partner. Look codes up with reference_codes table=partnerAreas. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `period` | string | Yes | Period(s): YYYY (annual) or YYYYMM (monthly); a comma-separated list and/or inclusive ranges (2012-2019, 201901-201906). At most 12 periods after expansion; each costs one upstream request. Pattern: ^\d{4}(\d{2})?(-\d{4}(\d{2})?)?(,\d{4}(\d{2})?(-\d{4}(\d{2})?)?)*$. |
| `reporter_code` | string | Yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `type_code` | string | No | Type of trade: C commodities (goods), S services. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 438,
  "observed_at_ms": 1797167782586,
  "periods": [
    {
      "count": 438,
      "period": "2012",
      "source_url": "https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period=2012&cmdCode=TOTAL&includeDesc=true",
      "truncated": false
    }
  ],
  "records": [
    {
      "aggr_level": 0,
      "alt_qty": null,
      "alt_qty_unit_abbr": "N/A",
      "cif_value": 1818199227571,
      "classification_code": "H4",
      "cmd_code": "TOTAL",
      "cmd_desc": "All Commodities",
      "customs_code": "C00",
      "customs_desc": "TOTAL CPC",
      "flow_code": "M",
      "flow_desc": "Import",
      "fob_value": null,
      "freq_code": "A",
      "gross_wgt": null,
      "is_aggregate": false,
      "is_leaf": false,
      "is_net_wgt_estimated": false,
      "is_qty_estimated": false,
      "is_reported": true,
      "mot_code": 0,
      "mot_desc": "TOTAL MOT",
      "net_wgt": null,
      "partner2_code": 0,
      "partner2_desc": "World",
      "partner_code": 0,
      "partner_desc": "World",
      "partner_iso": "W00",
      "period": "2012",
      "primary_value": 1818199227571,
      "qty": null,
      "qty_unit_abbr": "N/A",
      "qty_unit_code": -1,
      "reporter_code": 156,
      "reporter_desc": "China",
      "reporter_iso": "CHN",
      "type_code": "C"
    }
  ],
  "request": {
    "classification": "HS",
    "cmd_code": "TOTAL",
    "flow_code": null,
    "freq_code": "A",
    "include_desc": true,
    "partner_code": null,
    "periods": [
      "2012"
    ],
    "reporter_code": "156",
    "type_code": "C"
  },
  "truncated": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of trade records returned across all requested periods. |
| `periods[].period` | The specific year (YYYY) or month (YYYYMM) for which trade data was retrieved. |
| `periods[].truncated` | Boolean indicating whether the upstream API's 500-record cap was reached for this period. |
| `records[].primary_value` | Primary trade value in USD, reflecting CIF for imports and FOB for exports. |
| `records[].flow_code` | Trade flow direction code, such as M for import or X for export. |
| `records[].cmd_code` | Commodity classification code, such as TOTAL or an HS/SITC product code. |
| `records[].reporter_code` | UN M49 numeric country code for the reporting entity. |
| `records[].partner_code` | UN M49 numeric country code for the trading partner, where 0 represents World. |
| `records[].net_wgt` | Net weight of the traded goods, or null if unrecorded. |
| `records[].qty` | Reported quantity of goods corresponding to the measurement unit in qty_unit_abbr. |

### Notes

- Up to 12 periods can be requested in a single call via comma-separated lists or ranges (such as '2012-2019'); each period is fetched individually and capped upstream at 500 records.
- Setting partner_code to '0' returns the world total for the reporter, while omitting it returns a partner-by-partner breakdown.
- Country and partner area codes can be validated using the [un-comtrade/reference-codes](/apis/un-comtrade/reference-codes) API.
- Descriptive text labels (reporter_desc, partner_desc, cmd_desc) will be returned as null unless include_desc is set to true.
- Data comes from UN Comtrade and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/trade-data.json`](../../../catalog/models/un-comtrade/trade-data.json) · Store page: https://www.sandbase.ai/model/un-comtrade/trade-data
