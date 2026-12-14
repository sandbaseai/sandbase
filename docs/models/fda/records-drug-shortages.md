# FDA Records Drug Shortages API: pricing, parameters and code examples

`fda/records-drug-shortages` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

FDA drug shortage entries: generic name, company, presentation, status (Current, Resolved, To Be Discontinued), therapeutic category and posting and change dates.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-drug-shortages"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-drug-shortages', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-drug-shortages", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-drug-shortages", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-drug-shortages` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

FDA drug shortage entries: generic name, company, presentation, status (Current, Resolved, To Be Discontinued), therapeutic category and posting and change dates. Search e.g. generic_name:amoxicillin, status:Current or company_name:Pfizer, or resolve a package_ndc using record_id; one package NDC can appear in more than one entry.

### When to use

FDA drug shortage entries: generic name, company, presentation, status (Current, Resolved, To Be Discontinued), therapeutic category and posting and change dates. Search e.g. generic_name:amoxicillin, status:Current or company_name:Pfizer, or resolve a package_ndc using record_id; one package NDC can appear in more than one entry.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-drug-shortages" \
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
  "dataset": "drug_shortages",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-11",
  "next_skip": 5,
  "observed_at_ms": 1797196922200,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "availability": "Available",
        "company_name": "Baxter Healthcare",
        "contact_info": "888-229-0001",
        "dosage_form": "Injection",
        "generic_name": "Dextrose Monohydrate 5% Injection",
        "initial_posting_date": "02/14/2022",
        "openfda": {
          "application_number": [
            "NDA016673"
          ],
          "brand_name": [
            "DEXTROSE"
          ],
          "generic_name": [
            "DEXTROSE MONOHYDRATE"
          ],
          "manufacturer_name": [
            "Baxter Healthcare Corporation"
          ],
          "package_ndc": [
            "0338-0017-10"
          ],
          "product_ndc": [
            "0338-0017"
          ],
          "product_type": [
            "HUMAN PRESCRIPTION DRUG"
          ],
          "route": [
            "INTRAVENOUS"
          ],
          "rxcui": [
            "1795477"
          ],
          "spl_id": [
            "9c644eb4-5844-415a-8c01-4459d98af222"
          ],
          "spl_set_id": [
            "3bb406a9-f5cb-403a-b1bb-5c4facbea3d5"
          ],
          "substance_name": [
            "DEXTROSE MONOHYDRATE"
          ],
          "unii": [
            "LX22YL083G"
          ]
        },
        "package_ndc": "0338-0017-41",
        "presentation": "Dextrose 5% In Plastic Container, Injection, 50 g/1000 mL (NDC 0338-0017-41)",
        "status": "Current",
        "therapeutic_category": [
          "Endocrinology/Metabolism"
        ],
        "update_date": "12/03/2026",
        "update_type": "Reverified"
      },
      "record_id": "0338-0017-41",
      "source_url": "https://api.fda.gov/drug/shortages.json?search=package_ndc%3A%220338-0017-41%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/drug/shortages.json?skip=0&limit=5",
  "total_matching": 1596
}
```

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-drug-shortages.json`](../../../catalog/models/fda/records-drug-shortages.json) · Store page: https://www.sandbase.ai/model/fda/records-drug-shortages
