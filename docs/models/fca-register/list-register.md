# FCA Register List Register API: pricing, parameters and code examples

`fca-register/list-register` · data API · FCA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You need the complete list of registered cryptoasset firms or of unregistered cryptoasset businesses the FCA warns about.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fca-register/list-register", "register": "cryptoasset_registered"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fca-register/list-register', {'register': 'cryptoasset_registered'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fca-register/list-register", {
  "register": "cryptoasset_registered"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fca-register/list-register", sandbase.Params{
	"register": "cryptoasset_registered",
})
```

Same call via the path form: `POST /v1/api/fca-register/list-register` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of the client-side slice  |
| `register` | string | yes | `cryptoasset_registered` (CA) or `cryptoasset_unregistered` (U)  |
| `page_size` | number |  | Rows per page (default 20)  |

## Details

This API retrieves pre-set lists of cryptoasset entities tracked by the UK Financial Conduct Authority (FCA). It requires the `register` parameter to select either registered entities (`cryptoasset_registered`) or warned unregistered businesses (`cryptoasset_unregistered`). It accepts optional `page` and `page_size` parameters to paginate through the full list.

### Use cases

- Screening cryptoasset vendors or counter-parties against the FCA list of registered firms.
- Checking incoming transactions or partners against the FCA warning list of unregistered crypto businesses.
- Auditing client onboarding workflows for compliance with UK Money Laundering Regulations.
- Extracting FCA Firm Reference Numbers (FRNs) to fetch full firm profiles for compliance records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fca-register/list-register" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"register": "cryptoasset_registered"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 1-based page of the client-side slice |
| `page_size` | number | No | Rows per page (default 20) |
| `register` | string | Yes | `cryptoasset_registered` (CA) or `cryptoasset_unregistered` (U) |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "next_page": 2,
  "observed_at_ms": 1797196986634,
  "page": 1,
  "page_size": 20,
  "register": "cryptoasset_registered",
  "results": [
    {
      "country": "UNITED KINGDOM",
      "emoney_status": "Authorised",
      "firm_id": "0010X00004H8km8QAB",
      "frn": "823590",
      "mld_status": "MLRs Registered",
      "mld_status_effective_date": "2026-07-31",
      "name": "Robinhood U.K. Ltd",
      "postcode": "EC3A 8BE",
      "source_url": "https://register.fca.org.uk/s/firm?id=0010X00004H8km8QAB",
      "status": "Authorised",
      "unregistered_from": null,
      "websites": []
    }
  ],
  "total": 75
}
```

### Response fields

| Field | Meaning |
|---|---|
| `register` | The register name requested, either cryptoasset_registered or cryptoasset_unregistered. |
| `total` | The total number of records available in the selected register. |
| `next_page` | The 1-based index of the next page of results, or null if no further pages exist. |
| `observed_at_ms` | The timestamp indicating when the register data was collected, in milliseconds since the Unix epoch. |
| `results[].firm_id` | The internal FCA identifier for the firm record. |
| `results[].frn` | The FCA Firm Reference Number assigned to the entity. |
| `results[].mld_status` | The firm's Money Laundering Regulations registration status. |
| `results[].mld_status_effective_date` | The date when the entity's current Money Laundering Regulations status took effect, formatted as YYYY-MM-DD. |
| `results[].source_url` | The direct URL to the firm's entry on the public FCA Register website. |

### Notes

- The `register` parameter must be set to either `cryptoasset_registered` or `cryptoasset_unregistered`.
- Pagination is 1-based; default page size is 20 rows.
- You can use the `firm_id` from the results to look up comprehensive firm records via [fca-register/get-firm](/apis/fca-register/get-firm).
- Data comes from FCA Register and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fca-register/list-register.json`](../../../catalog/models/fca-register/list-register.json) · Store page: https://www.sandbase.ai/model/fca-register/list-register
