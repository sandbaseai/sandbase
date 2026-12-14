# FCA Register Get Individual API: pricing, parameters and code examples

`fca-register/get-individual` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have an individual_id (from search_individuals, a firm's individuals or a register URL) and need the full record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/get-individual"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/get-individual', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/get-individual", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/get-individual", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fca-register/get-individual` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A register individual URL, https://register.fca.org.uk/s/individual?id=...  |
| `individual_id` | string |  | Register id of the individual (`003b000000ioTrTAAU`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$.  |

## Details

Read one individual's register record (ShPo_LEX_Reg_IndividualDetailsController.initMethod) by register id or from a pasted /s/individual?id= URL: IRN, names, status and the register's status copy, role type, current and previous controlled functions with firm ids, disciplinary history and the principal addresses of the firms involved.

### When to use

You have an individual_id (from search_individuals, a firm's individuals or a register URL) and need the full record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/get-individual" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `individual_id` | string | No | Register id of the individual (`003b000000ioTrTAAU`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$. |
| `url` | string | No | A register individual URL, https://register.fca.org.uk/s/individual?id=... |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "active_involvement_count": 0,
  "commonly_used_name": null,
  "controlled_functions": [
    {
      "effective_date": "2015-03-17",
      "end_date": "2019-12-08",
      "firm_frn": "668919",
      "firm_id": "001b000000j3tCmAAI",
      "firm_name": "AW Smith (Farm Machinery) Limited",
      "firm_status": "Cancelled",
      "function": "CF8 Apportionment and Oversight",
      "status": "Withdrawn"
    }
  ],
  "disciplinary_headline": "No FCA or PRA disciplinary or regulatory action.",
  "disciplinary_history": [],
  "firm_addresses": [
    {
      "address": {
        "country": "UNITED KINGDOM",
        "county": "Lincolnshire",
        "email": null,
        "lines": [
          "Tattershall Way"
        ],
        "phone": "+44 01507605441",
        "postcode": "LN11 0HH",
        "town": "Louth",
        "website": "www.louthtractors.co.uk"
      },
      "firm_id": "001b000000j3tCmAAI",
      "firm_name": "AW Smith (Farm Machinery) Limited"
    }
  ],
  "first_name": "John",
  "headline": "This individual is no longer in a role that requires regulatory approval.",
  "individual_id": "003b000000ioTrTAAU",
  "irn": "JXS03010",
  "last_name": "Smith",
  "name": "John Smith",
  "observed_at_ms": 1791167088294,
  "previous_names": null,
  "role_type": "Approved Person",
  "source_url": "https://register.fca.org.uk/s/individual?id=003b000000ioTrTAAU",
  "status": "Regulatory approval no longer required",
  "status_code": "I",
  "status_label": "Regulatory approval no longer required"
}
```

### Notes

- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/get-individual.json`](../../../catalog/models/fca-register/get-individual.json) · Store page: https://www.sandbase.ai/model/fca-register/get-individual
