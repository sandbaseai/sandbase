# FDA Records Drug Labels API: pricing, parameters and code examples

`fda/records-drug-labels` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search structured drug labeling and resolve a source label id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-drug-labels"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-drug-labels', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-drug-labels", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-drug-labels", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-drug-labels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

The FDA Records Drug Labels API returns structured drug labeling data, including active ingredients, indications, dosages, warnings, and associated packaging metadata. It accepts search queries formatted as openFDA expressions, source record IDs, and standard pagination parameters. Note that the presence of a label in this dataset does not establish FDA approval.

### Use cases

- Look up active ingredients, inactive ingredients, and dosages for over-the-counter and prescription medications.
- Retrieve safety warnings, contraindications, and adverse reaction sections associated with a specific drug label.
- Map National Drug Code (NDC) numbers and SPL identifiers to specific manufacturer label submissions.
- Monitor updates to drug labeling text by tracking effective dates and version numbers across submissions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-drug-labels" \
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
  "dataset": "drug_labels",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-11",
  "next_skip": 5,
  "observed_at_ms": 1797196919580,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "active_ingredient": [
          "ACTIVE INGREDIENT SILICEA HPUS 2X and higher"
        ],
        "do_not_use": [
          "Do not use if capseal is broken or missing. Close the cap tightly after use."
        ],
        "dosage_and_administration": [
          "DOSAGE Adults- Take 4 or 6 Pellets by mouth, three times daily or as suggested by physician. Children 2 years and older- take 1/2 the adult dose."
        ],
        "effective_time": "20210902",
        "id": "ca7bbcc8-2354-375c-e053-2995a90a72a0",
        "inactive_ingredient": [
          "INACTIVE INGREDIENTS Sucrose"
        ],
        "indications_and_usage": [
          "INDICATIONS Condition listed above or as directed by the physician"
        ],
        "keep_out_of_reach_of_children": [
          "Keep this and all medication out of reach of children"
        ],
        "openfda": {
          "brand_name": [
            "SILICEA"
          ],
          "generic_name": [
            "SILICEA"
          ],
          "is_original_packager": [
            true
          ],
          "manufacturer_name": [
            "Rxhomeo Private Limited d.b.a. Rxhomeo, Inc"
          ],
          "package_ndc": [
            "15631-0404-0"
          ],
          "product_ndc": [
            "15631-0404"
          ],
          "product_type": [
            "HUMAN OTC DRUG"
          ],
          "route": [
            "ORAL"
          ],
          "spl_id": [
            "ca7bbcc8-2354-375c-e053-2995a90a72a0"
          ],
          "spl_set_id": [
            "0000025c-6dbf-4af7-a741-5cbacaed519a"
          ],
          "substance_name": [
            "SILICON DIOXIDE"
          ],
          "unii": [
            "ETJ7Z6XBU4"
          ],
          "upc": [
            "8907460005526"
          ]
        },
        "package_label_principal_display_panel": [
          "Mini-Label Label-Pellets Blister-Pack Carton-Pack"
        ],
        "pregnancy_or_breast_feeding": [
          "As with any drug, if you are pregnant, or nursing a baby, seek professional advice before taking this product."
        ],
        "purpose": [
          "USES USES: Temporary Relief - Acne, Boils* * Claims based on traditional homeopathic practice, not accepted medical evidence. Not FDA evaluated."
        ],
        "questions": [
          "QUESTIONS OR COMMENTS www.Rxhomeo.com | 1.888.2796642 | info@rxhomeo.com Rxhomeo, Inc 3200 Commander Dr, Ste 100-W1, Carrollton, TX 75006 USA"
        ],
        "set_id": "0000025c-6dbf-4af7-a741-5cbacaed519a",
        "spl_product_data_elements": [
          "SILICEA SILICEA SUCROSE SILICON DIOXIDE SILICON DIOXIDE"
        ],
        "stop_use": [
          "If symptoms do not improve in 4 days, or worsen, discontinue use and seek assistance of health professional."
        ],
        "storage_and_handling": [
          "STORAGE Store in a cool dark place"
        ],
        "version": "2",
        "warnings": [
          "WARNINGS This product is to be used for self-limiting conditions If symptoms do not improve in 4 days, or worsen, discontinue use and seek assistance of heal..."
        ]
      },
      "record_id": "ca7bbcc8-2354-375c-e053-2995a90a72a0",
      "source_url": "https://api.fda.gov/drug/label.json?search=id%3A%22ca7bbcc8-2354-375c-e053-2995a90a72a0%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/drug/label.json?skip=0&limit=5",
  "total_matching": 265657
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_matching` | The total number of drug label records matching the specified search criteria. |
| `records[].record_id` | The unique source identifier for the specific drug label entry. |
| `records[].data.id` | The unique Structured Product Labeling (SPL) document identifier. |
| `records[].data.effective_time` | The effective date of the label version formatted as YYYYMMDD. |
| `records[].data.active_ingredient[]` | The text describing active ingredients and their concentrations from the drug facts panel. |
| `records[].data.indications_and_usage[]` | The approved indications, medical conditions, or symptoms the drug is intended to treat. |
| `records[].data.warnings[]` | The primary safety warnings and usage cautions listed on the drug label. |
| `records[].data.openfda.brand_name[]` | Commercial brand names under which the drug product is marketed. |
| `records[].data.openfda.product_ndc[]` | The National Drug Code product segment identifying the labeler and product formulation. |
| `records[].data.openfda.route[]` | The administration routes for the drug, such as ORAL or TOPICAL. |

### Notes

- The 'query' and 'record_id' parameters are mutually exclusive; omit both to browse the dataset in default source order.
- Query filters use openFDA syntax (such as 'openfda.brand_name:aspirin') with unencoded spaces around operators like AND, OR, and TO.
- Results support offset pagination using the 'skip' and 'limit' parameters, with 'next_skip' indicating the next offset.
- For packaged product details and directory listings by NDC, query [fda/records-drug-ndc](/apis/fda/records-drug-ndc) or check regulatory approval status with [fda/records-drug-applications](/apis/fda/records-drug-applications).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-drug-labels.json`](../../../catalog/models/fda/records-drug-labels.json) · Store page: https://www.sandbase.ai/model/fda/records-drug-labels
