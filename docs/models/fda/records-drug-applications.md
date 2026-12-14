# FDA Records Drug Applications API: pricing, parameters and code examples

`fda/records-drug-applications` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search Drugs@FDA applications and submission histories, or resolve an application_number.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-drug-applications"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-drug-applications', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-drug-applications", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-drug-applications", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-drug-applications` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

Search Drugs@FDA applications and submission histories, or resolve an application_number. Inspect submission statuses: a returned record alone is not proof of current approval or availability.

### When to use

Search Drugs@FDA applications and submission histories, or resolve an application_number. Inspect submission statuses: a returned record alone is not proof of current approval or availability.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-drug-applications" \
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dataset": "drug_applications",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-09-15",
  "next_skip": 1,
  "observed_at_ms": 1789509514341,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "application_number": "ANDA088119",
        "products": [
          {
            "active_ingredients": [
              {
                "name": "ISONIAZID",
                "strength": "300MG"
              }
            ],
            "brand_name": "ISONIAZID",
            "dosage_form": "TABLET",
            "marketing_status": "Discontinued",
            "product_number": "001",
            "reference_drug": "No",
            "reference_standard": "No",
            "route": "ORAL"
          }
        ],
        "sponsor_name": "DURAMED PHARMS BARR",
        "submissions": [
          {
            "submission_class_code": "LABELING",
            "submission_class_code_description": "Labeling",
            "submission_number": "15",
            "submission_status": "AP",
            "submission_status_date": "19970512",
            "submission_type": "SUPPL"
          }
        ]
      },
      "record_id": "ANDA088119",
      "source_url": "https://api.fda.gov/drug/drugsfda.json?search=application_number%3A%22ANDA088119%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/drug/drugsfda.json?skip=0&limit=1",
  "total_matching": 29329
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-drug-applications.json`](../../../catalog/models/fda/records-drug-applications.json) · Store page: https://www.sandbase.ai/model/fda/records-drug-applications
