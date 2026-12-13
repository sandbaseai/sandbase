# UN Comtrade Tariffline Data API: pricing, parameters and code examples

`un-comtrade/tariffline-data` · data API · UN Comtrade · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Which national tariff lines under an HS6 code a reporter traded with a partner in a period, with value, quantity and weight, e.g.

## Pricing

- **$0.01 per call** (USD)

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

National tariff-line trade records (reporter's own 8-10 digit codes) from the public tariffline preview (GET /public/v1/previewTariffline/{type}/{freq}/{classification}). One request per call; the API silently caps the answer at 500 records and `truncated` says so. Tariffline rows carry no description for national codes (cmd_desc null) and mode of transport / customs / second partner only where the reporter posts them.

### When to use

Which national tariff lines under an HS6 code a reporter traded with a partner in a period, with value, quantity and weight, e.g. USA imports from China under 850440 in 2019. For HS6-and-above aggregates use trade_data.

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

### Notes

- Data comes from UN Comtrade through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/un-comtrade/tariffline-data.json`](../../../catalog/models/un-comtrade/tariffline-data.json) · Store page: https://www.sandbase.ai/model/un-comtrade/tariffline-data
