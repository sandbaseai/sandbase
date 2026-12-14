# UN Comtrade Tariffline Data API: pricing, parameters and code examples

`un-comtrade/tariffline-data` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Which national tariff lines under an HS6 code a reporter traded with a partner in a period, with value, quantity and weight, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "un-comtrade/tariffline-data", "period": "2012", "reporter_code": "156"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('un-comtrade/tariffline-data', {'period': '2012', 'reporter_code': '156'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("un-comtrade/tariffline-data", {
  "period": "2012",
  "reporter_code": "156"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "un-comtrade/tariffline-data", sandbase.Params{
	"period": "2012",
	"reporter_code": "156",
})
```

Same call via the path form: `POST /v1/api/un-comtrade/tariffline-data` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `period` | string | yes | Period(s) YYYY or YYYYMM, comma-separated. Pattern: ^\d{4}(\d{2})?(,\d{4}(\d{2})?)*$.  |
| `cmd_code` | string |  | Commodity code(s), comma-separated: HS6 codes select every national line beneath them; national 8-10 digit codes are accepted as the reporter posts them. Pattern: ^[A-Za-z0-9]{1,12}(,[A-Za-z0-9]{1,12})*$.  |
| `mot_code` | string |  | Mode of transport code(s), comma-separated (0 total). Pattern: ^\d{1,4}(,\d{1,4})*$.  |
| `flow_code` | string |  | Trade flow code(s), comma-separated: M import, X export, RM re-import, RX re-export, MIP/XIP/MOP/XOP/MIF/XIF/DX/FM sub-flows. Omit for every flow. Pattern: ^[A-Za-z]{1,3}(,[A-Za-z]{1,3})*$.  |
| `freq_code` | string |  | Frequency: A annual (period YYYY), M monthly (period YYYYMM).  |
| `type_code` | string |  | Type of trade: C commodities (goods), S services.  |
| `customs_code` | string |  | Customs procedure code(s), comma-separated (C00 total). Pattern: ^[A-Za-z0-9]{1,4}(,[A-Za-z0-9]{1,4})*$.  |
| `include_desc` | boolean |  | Ask the API for description and ISO columns.  |
| `partner_code` | string |  | Partner area code(s), comma-separated. 0 is World (the reporter's total); omit for a breakdown by every partner. Look codes up with reference_codes table=partnerAreas. Pattern: ^\d{1,4}(,\d{1,4})*$.  |
| `partner2_code` | string |  | Second partner (consignment) code(s), comma-separated. Pattern: ^\d{1,4}(,\d{1,4})*$.  |
| `reporter_code` | string | yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$.  |
| `classification` | string |  | HS edition in the URL path (tariffline is goods only).  |

## Details

The UN Comtrade Tariffline Data API returns detailed national tariff-line trade records, reporting commodities at the reporter country's 8- to 10-digit code level. Requests require a reporting country code and time period, with optional filters for commodity codes, trading partners, trade flows, and transport modes. Aggregate trade flows at the HS6 level or above should instead be queried using the standard trade data endpoint.

### Use cases

- Analyze trade volume and values for specific national tariff lines under an HS6 subheading between two countries.
- Examine import and export trade statistics for a reporting nation broken down by customs procedures or transit modes.
- Inspect reported primary values and physical shipment quantities for individual national product categories.
- Compare bilateral trade differences between a primary partner country and a second consignment partner.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/un-comtrade/tariffline-data" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"period": "2012", "reporter_code": "156"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `classification` | string | No | HS edition in the URL path (tariffline is goods only). |
| `cmd_code` | string | No | Commodity code(s), comma-separated: HS6 codes select every national line beneath them; national 8-10 digit codes are accepted as the reporter posts them. Pattern: ^[A-Za-z0-9]{1,12}(,[A-Za-z0-9]{1,12})*$. |
| `customs_code` | string | No | Customs procedure code(s), comma-separated (C00 total). Pattern: ^[A-Za-z0-9]{1,4}(,[A-Za-z0-9]{1,4})*$. |
| `flow_code` | string | No | Trade flow code(s), comma-separated: M import, X export, RM re-import, RX re-export, MIP/XIP/MOP/XOP/MIF/XIF/DX/FM sub-flows. Omit for every flow. Pattern: ^[A-Za-z]{1,3}(,[A-Za-z]{1,3})*$. |
| `freq_code` | string | No | Frequency: A annual (period YYYY), M monthly (period YYYYMM). |
| `include_desc` | boolean | No | Ask the API for description and ISO columns. |
| `mot_code` | string | No | Mode of transport code(s), comma-separated (0 total). Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `partner2_code` | string | No | Second partner (consignment) code(s), comma-separated. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `partner_code` | string | No | Partner area code(s), comma-separated. 0 is World (the reporter's total); omit for a breakdown by every partner. Look codes up with reference_codes table=partnerAreas. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `period` | string | Yes | Period(s) YYYY or YYYYMM, comma-separated. Pattern: ^\d{4}(\d{2})?(,\d{4}(\d{2})?)*$. |
| `reporter_code` | string | Yes | UN M49 numeric reporter code(s), comma-separated (156 China, 842 USA, 276 Germany). Look codes up with reference_codes table=Reporters. Pattern: ^\d{1,4}(,\d{1,4})*$. |
| `type_code` | string | No | Type of trade: C commodities (goods), S services. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 500,
  "observed_at_ms": 1797167781916,
  "records": [
    {
      "aggr_level": null,
      "alt_qty": 0,
      "alt_qty_unit_abbr": "N/A",
      "cif_value": 0,
      "classification_code": "H4",
      "cmd_code": "84143013",
      "cmd_desc": null,
      "customs_code": "-1",
      "customs_desc": "N/A",
      "flow_code": "X",
      "flow_desc": "Export",
      "fob_value": 6929436,
      "freq_code": "A",
      "gross_wgt": 0,
      "is_aggregate": null,
      "is_leaf": null,
      "is_net_wgt_estimated": null,
      "is_qty_estimated": null,
      "is_reported": null,
      "mot_code": -1,
      "mot_desc": "Not available or not specified.",
      "net_wgt": 0,
      "partner2_code": -1,
      "partner2_desc": "N/A",
      "partner_code": 608,
      "partner_desc": "Philippines",
      "partner_iso": "PHL",
      "period": "2012",
      "primary_value": 6929436,
      "qty": 141114,
      "qty_unit_abbr": "u",
      "qty_unit_code": 5,
      "reporter_code": 156,
      "reporter_desc": "China",
      "reporter_iso": "CHN",
      "type_code": "C"
    }
  ],
  "request": {
    "classification": "HS",
    "cmd_code": null,
    "customs_code": null,
    "flow_code": null,
    "freq_code": "A",
    "include_desc": true,
    "mot_code": null,
    "partner2_code": null,
    "partner_code": null,
    "period": "2012",
    "reporter_code": "156",
    "type_code": "C"
  },
  "source_url": "https://comtradeapi.un.org/public/v1/previewTariffline/C/A/HS?reporterCode=156&period=2012&includeDesc=true",
  "truncated": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of trade records returned in the current response payload. |
| `truncated` | A boolean indicating whether the response exceeded the maximum limit of 500 records and was cut off. |
| `records[].cmd_code` | The reporter's national commodity classification code, typically 8 to 10 digits long. |
| `records[].cmd_desc` | The description of the commodity code, which is null for national tariff line codes. |
| `records[].flow_code` | The code designating the trade flow direction, such as 'X' for exports or 'M' for imports. |
| `records[].primary_value` | The primary monetary value of the traded line item, reported in US dollars. |
| `records[].qty` | The net reported quantity of goods traded for the line item. |
| `records[].qty_unit_abbr` | The abbreviation of the unit of measurement applied to the quantity field, such as 'u' for units. |
| `records[].reporter_code` | The UN M49 numeric country code for the reporting economy. |
| `records[].partner_code` | The UN M49 numeric country or territory code for the trading partner, where 0 indicates the World total. |

### Notes

- Responses are capped at a maximum of 500 records per call; check the `truncated` field to verify if the output was limited.
- National tariff-line descriptions are not provided and return as `null` in `records[].cmd_desc`.
- Country and partner identifiers use numeric UN M49 codes, which can be retrieved using [un-comtrade/reference-codes](/apis/un-comtrade/reference-codes).
- For standard HS6 or higher-level commodity aggregates without national tariff-line extensions, use [un-comtrade/trade-data](/apis/un-comtrade/trade-data).
- Data comes from UN Comtrade and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/tariffline-data.json`](../../../catalog/models/un-comtrade/tariffline-data.json) · Store page: https://www.sandbase.ai/model/un-comtrade/tariffline-data
