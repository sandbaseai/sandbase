# FDA Records Drug Applications API: pricing, parameters and code examples

`fda/records-drug-applications` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search Drugs@FDA applications and submission histories, or resolve an application_number.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API retrieves FDA drug application and submission histories from the Drugs@FDA database, including active ingredients, dosage forms, marketing status, and submission review outcomes. It accepts either a plain search query expression, an exact record identifier, or pagination controls to browse records. The returned records represent historical and current filings; a record's presence does not guarantee current market approval or product availability.

### Use cases

- Look up regulatory submission histories and approval dates for a known application number like ANDA076259.
- Verify product formulation details including active ingredient strengths, dosage forms, and administration routes.
- Check historical marketing status changes such as whether a specific product version is prescription or discontinued.
- Monitor supplemental review submissions and labeling changes filed by pharmaceutical sponsors.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "dataset": "drug_applications",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-11",
  "next_skip": 5,
  "observed_at_ms": 1797196917768,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "application_number": "ANDA076259",
        "products": [
          {
            "active_ingredients": [
              {
                "name": "MILRINONE LACTATE",
                "strength": "EQ 20MG BASE/100ML (EQ 0.2MG BASE/ML)"
              }
            ],
            "brand_name": "MILRINONE LACTATE IN DEXTROSE 5% IN PLASTIC CONTAINER",
            "dosage_form": "INJECTABLE",
            "marketing_status": "Discontinued",
            "product_number": "001",
            "reference_drug": "No",
            "reference_standard": "No",
            "route": "INJECTION"
          }
        ],
        "sponsor_name": "BAXTER HLTHCARE",
        "submissions": [
          {
            "submission_number": "1",
            "submission_status": "AP",
            "submission_status_date": "20020808",
            "submission_type": "ORIG"
          }
        ]
      },
      "record_id": "ANDA076259",
      "source_url": "https://api.fda.gov/drug/drugsfda.json?search=application_number%3A%22ANDA076259%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/drug/drugsfda.json?skip=0&limit=5",
  "total_matching": 29516
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].record_id` | The unique application identifier used by the source dataset, matching the FDA application number. |
| `records[].data.application_number` | The FDA application identifier, such as an ANDA or NDA prefix followed by a numeric string. |
| `records[].data.sponsor_name` | The name of the company or organization sponsoring the drug application. |
| `records[].data.products[].brand_name` | The proprietary or trade name of the specific drug product. |
| `records[].data.products[].dosage_form` | The physical form of the drug product, such as TABLET, CAPSULE, or INJECTABLE. |
| `records[].data.products[].marketing_status` | The commercial availability status of the product, such as Prescription or Discontinued. |
| `records[].data.products[].active_ingredients[].name` | The chemical or non-proprietary name of an active ingredient in the product. |
| `records[].data.submissions[].submission_type` | The classification of the filing, such as ORIG for original applications or SUPPL for supplements. |
| `records[].data.submissions[].submission_status` | The FDA status code for the submission, such as AP for approved. |
| `records[].data.submissions[].submission_status_date` | The date of the submission action in YYYYMMDD format. |

### Notes

- The query and record_id parameters are mutually exclusive; pass neither parameter to page through the default order.
- Search expressions must not be URL-encoded, must use literal spaces around boolean operators (AND, OR, TO), and do not use '+' as a space.
- Paging is handled via the skip and limit parameters, with the next starting index returned in next_skip.
- To access related application approval packages and review letters, use [fda/records-drug-application-documents](/apis/fda/records-drug-application-documents) or [fda/records-complete-response-letters](/apis/fda/records-complete-response-letters).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-drug-applications.json`](../../../catalog/models/fda/records-drug-applications.json) · Store page: https://www.sandbase.ai/model/fda/records-drug-applications
