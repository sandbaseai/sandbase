# FDA Records Drug Ndc API: pricing, parameters and code examples

`fda/records-drug-ndc` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

NDC Directory product listings: product NDC, brand and generic names, labeler, dosage form, route, active ingredients, marketing category and packages.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/records-drug-ndc"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/records-drug-ndc', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/records-drug-ndc", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/records-drug-ndc", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/records-drug-ndc` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Plain openFDA search expression, e.g. product_description:aspirin or report_date:[20250101 TO 20251231]. Use spaces around AND, OR and TO; do not URL-encode the expression or use + as a space. Literal plus signs are…  |
| `record_id` | string |  | Source identifier returned by this dataset. Exact quoted lookup; mutually exclusive with query. Pattern: ^[A-Za-z0-9-]{1,100}$.  |

## Details

This API retrieves National Drug Code (NDC) Directory product listings published by the FDA, covering both prescription and over-the-counter drugs. It provides details on active ingredients, dosage forms, packaging configurations, routes of administration, and marketing status. You can query records using openFDA search syntax or look up a specific product using its product NDC via the record identifier.

### Use cases

- Verify package-level NDC codes and packaging descriptions for pharmacy inventory systems.
- Identify active pharmaceutical ingredients and their strengths for a given brand or generic drug.
- Check drug marketing categories, application numbers, and listing expiration dates.
- Track pharmaceutical labelers and manufacturers associated with specific drug products.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/records-drug-ndc" \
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
  "dataset": "drug_ndc",
  "disclaimer": "Do not rely on openFDA to make decisions regarding medical care. While we make every effort to ensure that data is accurate, you should assume all results ar...",
  "last_updated": "2026-12-11",
  "next_skip": 5,
  "observed_at_ms": 1797196919774,
  "pagination_truncated": false,
  "records": [
    {
      "data": {
        "active_ingredients": [
          {
            "name": "ZINC OXIDE",
            "strength": "120 mg/mL"
          }
        ],
        "application_number": "M020",
        "brand_name": "Halo Glow Skin Tint SPF50 -84520",
        "brand_name_base": "Halo Glow Skin Tint SPF50 -84520",
        "dosage_form": "LOTION",
        "finished": true,
        "generic_name": "Zinc Oxide",
        "labeler_name": "e.l.f. Cosmetics, Inc.",
        "listing_expiration_date": "20261231",
        "marketing_category": "OTC MONOGRAPH DRUG",
        "marketing_start_date": "20250505",
        "openfda": {
          "is_original_packager": [
            true
          ],
          "manufacturer_name": [
            "e.l.f. Cosmetics, Inc."
          ],
          "spl_set_id": [
            "31328845-9a67-d237-e063-6294a90a2a7f"
          ],
          "unii": [
            "SOI2LOH54Z"
          ]
        },
        "packaging": [
          {
            "description": "1 TUBE in 1 CARTON (76354-666-01)  / 30 mL in 1 TUBE",
            "marketing_start_date": "20250505",
            "package_ndc": "76354-666-01",
            "sample": false
          }
        ],
        "product_id": "76354-666_31353a67-e1f3-4de6-e063-6294a90a9648",
        "product_ndc": "76354-666",
        "product_type": "HUMAN OTC DRUG",
        "route": [
          "TOPICAL"
        ],
        "spl_id": "31353a67-e1f3-4de6-e063-6294a90a9648"
      },
      "record_id": "76354-666",
      "source_url": "https://api.fda.gov/drug/ndc.json?search=product_ndc%3A%2276354-666%22&skip=0&limit=1"
    }
  ],
  "skip": 0,
  "source_url": "https://api.fda.gov/drug/ndc.json?skip=0&limit=5",
  "total_matching": 138921
}
```

### Response fields

| Field | Meaning |
|---|---|
| `records[].record_id` | The product-level National Drug Code identifier (such as 76354-666) matching the listing. |
| `records[].data.brand_name` | The commercial trade name under which the drug product is marketed. |
| `records[].data.generic_name` | The non-proprietary or generic chemical name of the drug product. |
| `records[].data.dosage_form` | The physical form of the medication, such as LOTION or CAPSULE, COATED PELLETS. |
| `records[].data.active_ingredients[].name` | The established name of an active pharmaceutical ingredient in the drug. |
| `records[].data.active_ingredients[].strength` | The potency and measurement units of the active ingredient, such as 120 mg/mL or 40 mg/1. |
| `records[].data.packaging[].package_ndc` | The full 10- or 11-digit package-level NDC code identifying the specific container size and type. |
| `records[].data.marketing_category` | The regulatory pathway or category for marketing, such as ANDA or OTC MONOGRAPH DRUG. |
| `records[].data.listing_expiration_date` | The date when the drug listing is scheduled to expire, formatted as YYYYMMDD. |
| `records[].data.openfda.rxcui[]` | Standard concept identifiers from RxNorm associated with the medication. |

### Notes

- Use `query` for openFDA field searches (e.g., `brand_name:Lipitor`) or `record_id` for exact product NDC lookups, but do not supply both in the same request.
- Pagination is controlled using the `skip` and `limit` integer parameters, with `next_skip` indicating the offset for the subsequent batch.
- Drug listings in the NDC Directory do not represent FDA approval; you can cross-reference approved medications using [fda/records-orange-book](/apis/fda/records-orange-book) or review structured product information via [fda/records-drug-labels](/apis/fda/records-drug-labels).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/records-drug-ndc.json`](../../../catalog/models/fda/records-drug-ndc.json) · Store page: https://www.sandbase.ai/model/fda/records-drug-ndc
