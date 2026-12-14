# FCA Register Get Fund API: pricing, parameters and code examples

`fca-register/get-fund` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a fund_id (from search_funds, a sub-fund list or a register URL) and need the full record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/get-fund"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/get-fund', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/get-fund", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/get-fund", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fca-register/get-fund` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A register fund URL, https://register.fca.org.uk/s/product?id=...  |
| `fund_id` | string |  | Register id of the fund (`a3hSk000000N8sxIAC`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$.  |

## Details

Read one fund's register record (ShPo_LEX_Reg_ProductDetailsController.initMethod) by register id or from a pasted /s/product?id= URL: PRN, names, status and status copy, scheme/product type, legislative reference, dates, operator, the firms involved (operator, depositary/trustee, UK representative) with addresses, and the sub-funds of an umbrella.

### When to use

You have a fund_id (from search_funds, a sub-fund list or a register URL) and need the full record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/get-fund" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fund_id` | string | No | Register id of the fund (`a3hSk000000N8sxIAC`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$. |
| `url` | string | No | A register fund URL, https://register.fca.org.uk/s/product?id=... |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "effective_date": "2026-07-02",
  "fund_id": "a3hSk000000N8sxIAC",
  "involved_firms": [
    {
      "address": {
        "country": "IRELAND",
        "county": "Dublin 2",
        "email": null,
        "lines": [
          "30 Herbert Street"
        ],
        "phone": null,
        "postcode": "D02 W329",
        "town": null,
        "website": null
      },
      "firm_id": "001b000000MfHK2AAN",
      "frn": "186336",
      "name": "Brown Brothers Harriman Trustee Services (Ireland) Limited",
      "role": "CIS Trustee/Depositary",
      "uk_facilities_address": {
        "country": "UNITED KINGDOM",
        "county": null,
        "email": null,
        "lines": [
          "4th Floor"
        ],
        "phone": null,
        "postcode": "EC4N 8AF",
        "town": "London",
        "website": null
      }
    }
  ],
  "legislative_reference": "Section 271A Recognition of a CIS (Overseas Funds Regime)",
  "long_name": "Vanguard Funds PLC",
  "name": "Vanguard Funds PLC",
  "observed_at_ms": 1791167121573,
  "operator": {
    "firm_id": "001b000000MfHKFAA3",
    "frn": "186393",
    "name": "Vanguard Group (Ireland) Limited",
    "role": "CIS Operator"
  },
  "prn": "1059349",
  "product_type": "SICAV",
  "scheme_type": "Offshore",
  "source_url": "https://register.fca.org.uk/s/product?id=a3hSk000000N8sxIAC",
  "status": "Recognised",
  "status_description": "This is a fund set up in another country that can be marketed to investors in the UK and is available for investment.",
  "status_effective_date": "2026-07-02",
  "sub_fund_count": 52,
  "sub_funds": [
    {
      "fund_id": "a3hSk000000N8tTIAS",
      "name": "Vanguard Active EUR Corporate Bond UCITS ETF",
      "prn": "1059382",
      "product_type": "Other",
      "scheme_type": "Sub-Fund (Off-shore)",
      "source_url": "https://register.fca.org.uk/s/product?id=a3hSk000000N8tTIAS"
    }
  ]
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/get-fund.json`](../../../catalog/models/fca-register/get-fund.json) · Store page: https://www.sandbase.ai/model/fca-register/get-fund
