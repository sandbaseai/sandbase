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

This API retrieves an individual's complete record from the Financial Conduct Authority (FCA) register. It returns their Individual Reference Number (IRN), regulatory status, current and historical controlled functions, disciplinary history, and associated firm contact information. Requests require either an FCA register `individual_id` or a direct register profile `url`.

### Use cases

- Verify whether a financial professional currently holds active regulatory approval in the UK.
- Review an individual's historical Senior Management Functions (SMF) and Controlled Functions across past employers.
- Screen candidates for past FCA or PRA disciplinary actions during due diligence.
- Retrieve structured data for an individual profile discovered via an FCA register URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/get-individual" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"individual_id": "003b000000ioTrTAAU"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `individual_id` | string | No | Register id of the individual (`003b000000ioTrTAAU`) Pattern: ^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$. |
| `url` | string | No | A register individual URL, https://register.fca.org.uk/s/individual?id=... |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1797263118801,
  "previous_names": null,
  "role_type": "Approved Person",
  "source_url": "https://register.fca.org.uk/s/individual?id=003b000000ioTrTAAU",
  "status": "Regulatory approval no longer required",
  "status_code": "I",
  "status_label": "Regulatory approval no longer required"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `individual_id` | The 15- or 18-character alphanumeric identifier for the individual record in the FCA register. |
| `irn` | The Individual Reference Number assigned by the regulator (for example, JXS03010). |
| `status` | The current regulatory approval status of the individual, such as 'Regulatory approval no longer required'. |
| `role_type` | The regulatory designation of the individual, such as 'Approved Person'. |
| `controlled_functions[].function` | The specific controlled function or Senior Management Function held by the individual. |
| `controlled_functions[].effective_date` | The date the controlled function started, formatted as YYYY-MM-DD. |
| `controlled_functions[].end_date` | The date the controlled function ended, formatted as YYYY-MM-DD. |
| `controlled_functions[].firm_frn` | The Firm Reference Number of the entity where the function was held. |
| `disciplinary_headline` | A summary string indicating whether the individual has any recorded regulatory disciplinary action. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the profile data was captured. |

### Notes

- To look up an individual ID by name or IRN, use [fca-register/search-individuals](/apis/fca-register/search-individuals).
- Firm details returned in `controlled_functions[].firm_id` can be queried using [fca-register/get-firm](/apis/fca-register/get-firm).
- You can provide either an `individual_id` matching the pattern `^[A-Za-z0-9]{15}([A-Za-z0-9]{3})?$` or a full `url` starting with `https://register.fca.org.uk/s/individual?id=`.
- Dates across functions and history are returned in standard ISO YYYY-MM-DD format.
- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/get-individual.json`](../../../catalog/models/fca-register/get-individual.json) · Store page: https://www.sandbase.ai/model/fca-register/get-individual
