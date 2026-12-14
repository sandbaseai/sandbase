# FDA Records Device Clearances API: pricing, parameters and code examples

`fda/records-device-clearances` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search device 510(k) submission decision records and resolve a k_number.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-device-clearances"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-device-clearances', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-device-clearances", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-device-clearances", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-device-clearances` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

Search device 510(k) submission decision records and resolve a k_number. Preserve decision_code and decision_date; do not equate every returned submission with clearance or PMA approval.

### When to use

Search device 510(k) submission decision records and resolve a k_number. Preserve decision_code and decision_date; do not equate every returned submission with clearance or PMA approval.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-device-clearances" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Limit. |
| `query` | string | No | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are preserved. Mutually exclusive with record_id. Omit both to browse source default order. |
| `record_id` | string | No | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$. |
| `skip` | number | No | Skip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dataset": "device_clearances",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-11-30",
  "next_skip": 5,
  "observed_at_ms": 1797196915685,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "address_1": "12744 San Fernando Rd.",
        "address_2": "",
        "advisory_committee": "HO",
        "advisory_committee_description": "General Hospital",
        "applicant": "Maersk Medical A/S",
        "city": "Sylmar",
        "clearance_type": "Traditional",
        "contact": "DON  SELVEY",
        "country_code": "US",
        "date_received": "1999-05-24",
        "decision_code": "SESE",
        "decision_date": "1999-06-25",
        "decision_description": "Substantially Equivalent",
        "device_name": "MAERSK MEDICAL CONTOUR INFUSION SET",
        "expedited_review_flag": "",
        "k_number": "K991759",
        "openfda": {
          "device_class": "2",
          "device_name": "Set, Administration, Intravascular",
          "fei_number": [
            ""
          ],
          "medical_specialty_description": "General Hospital",
          "registration_number": [
            ""
          ],
          "regulation_number": "880.5440"
        },
        "postal_code": "91342",
        "product_code": "FPA",
        "review_advisory_committee": "HO",
        "state": "CA",
        "statement_or_summary": "Summary",
        "third_party_flag": "N",
        "zip_code": "91342"
      },
      "record_id": "K991759",
      "source_url": "https://api.fda.gov/device/510k.json?search=k_number%3A%22K991759%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/device/510k.json?skip=0&limit=5",
  "total_matching": 176902
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-device-clearances.json`](../../../catalog/models/fda/records-device-clearances.json) · Store page: https://www.sandbase.ai/model/fda/records-device-clearances
