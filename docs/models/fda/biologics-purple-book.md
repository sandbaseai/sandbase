# FDA Biologics Purple Book API: pricing, parameters and code examples

`fda/biologics-purple-book` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Biologic loss of exclusivity: when a reference product's 12-year exclusivity ends, which biosimilars and interchangeables cite a reference product, or what a BLA licenses.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/biologics-purple-book"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/biologics-purple-book', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/biologics-purple-book", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/biologics-purple-book", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/biologics-purple-book` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `name` | string |  | Proper or proprietary name words, e.g. adalimumab or Humira.  |
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `center` | string |  | Center.  |
| `applicant` | string |  | Applicant name words, e.g. Amgen.  |
| `bla_number` | string |  | BLA number, e.g. 125057 or BLA 125057.  |
| `approved_to` | string |  | Latest first approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `license_type` | string |  | 351(a): reference products and other stand-alone BLAs; 351(k): biosimilars, or those also found interchangeable.  |
| `approved_from` | string |  | Earliest first approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `reference_product` | string |  | Reference product name words: biosimilars and interchangeables citing it, e.g. Stelara.  |

## Details

This API retrieves records from the FDA Purple Book database covering licensed biological products evaluated by CDER and CBER, structured with one entry per Biologics License Application (BLA). It provides approval dates, licensing pathways, regulatory exclusivity periods, and licensed presentations with dosage forms, strengths, and administration routes. Searches accept parameters such as applicant name, BLA number, proprietary or proper drug names, license type, and approval date ranges.

### Use cases

- Track when an originator biologic's 12-year reference product exclusivity period expires.
- Identify all approved biosimilars and interchangeable products referencing a specific brand like Lucentis or Xgeva.
- Retrieve presentation details, strengths, and packaging formats licensed under a specific BLA number.
- Screen newly approved 351(k) biosimilar applications within a defined approval date range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/biologics-purple-book" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `applicant` | string | No | Applicant name words, e.g. Amgen. |
| `approved_from` | string | No | Earliest first approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `approved_to` | string | No | Latest first approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `bla_number` | string | No | BLA number, e.g. 125057 or BLA 125057. |
| `center` | string | No | Center. |
| `license_type` | string | No | 351(a): reference products and other stand-alone BLAs; 351(k): biosimilars, or those also found interchangeable. |
| `limit` | number | No | Limit. |
| `name` | string | No | Proper or proprietary name words, e.g. adalimumab or Humira. |
| `reference_product` | string | No | Reference product name words: biosimilars and interchangeables citing it, e.g. Stelara. |
| `skip` | number | No | Skip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "biologics": [
    {
      "applicant": "Xbrane Biopharma AB",
      "bla_number": "761187",
      "center": "CDER",
      "date_notes": [],
      "date_of_first_licensure": null,
      "first_approval_date": "2026-10-27",
      "first_interchangeable_exclusivity_expires": [],
      "license_number": "2207",
      "license_types": [
        "351(k) Biosimilar"
      ],
      "orphan_exclusivity_expires": [],
      "patent_list_provided": false,
      "products": [
        {
          "approval_date": "2026-10-27",
          "dosage_form": "Injection",
          "interchangeable_approval_date": null,
          "license_type": "351(k) Biosimilar",
          "licensure": "Licensed",
          "marketing_status": "Rx",
          "presentation": "Single-Dose Vial",
          "product_number": "001",
          "proprietary_name": "Lucamzi",
          "release_change": "new",
          "route": "Intravitreal",
          "strength": "10MG/ML (0.5MG/0.05ML)",
          "submission_type": "Original",
          "supplement_number": null
        }
      ],
      "proper_name": "ranibizumab-blrz",
      "proprietary_names": [
        "Lucamzi"
      ],
      "reference_product": {
        "proper_name": "ranibizumab",
        "proprietary_names": [
          "Lucentis"
        ]
      },
      "reference_product_exclusivity_expires": null
    }
  ],
  "file_release": "2026-10",
  "file_url": "https://www.accessdata.fda.gov/drugsatfda_docs/PurpleBook/2026/purplebook-search-October-data-download.csv",
  "license": {
    "attribution": "Source: U.S. Food and Drug Administration (FDA), Purple Book: Database of Licensed Biological Products (monthly data file). Use does not imply FDA endorsement.",
    "name": "Public domain (U.S. Government work)",
    "url": "https://www.fda.gov/about-fda/about-website/website-policies"
  },
  "next_skip": 10,
  "observed_at_ms": 1797196924136,
  "skip": 0,
  "source_url": "https://purplebooksearch.fda.gov/downloads",
  "total_matching": 865
}
```

### Response fields

| Field | Meaning |
|---|---|
| `biologics[].bla_number` | The Biologics License Application number assigned by the FDA, such as 761187. |
| `biologics[].applicant` | The pharmaceutical company or entity that holds the BLA license. |
| `biologics[].proper_name` | The non-proprietary chemical or biological name of the active ingredient, including the four-letter suffix. |
| `biologics[].license_types[]` | Regulatory license classifications, such as 351(a), 351(k) Biosimilar, or 351(k) Interchangeable. |
| `biologics[].reference_product.proprietary_names[]` | Brand names of the originator reference biologic cited by a biosimilar or interchangeable submission. |
| `biologics[].first_approval_date` | The earliest approval date recorded for the BLA, formatted as YYYY-MM-DD. |
| `biologics[].products[].strength` | Active ingredient potency and concentration for the presentation, such as 10MG/ML (0.5MG/0.05ML). |
| `biologics[].products[].dosage_form` | The pharmaceutical form of the product presentation, such as Injection. |
| `total_matching` | The total count of BLA records matching the supplied query filters. |

### Notes

- String query filters such as applicant, name, and reference_product match at the beginning of words.
- Date parameters approved_from and approved_to strictly require YYYY-MM-DD formatting.
- Pagination is controlled using limit and skip, with next_skip indicating the offset for the subsequent batch of results.
- For small-molecule drug exclusivities and patents, query [fda/records-orange-book](/apis/fda/records-orange-book); for CBER-curated cell and gene therapies, use [fda/biologics-cell-gene-therapies](/apis/fda/biologics-cell-gene-therapies).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/biologics-purple-book.json`](../../../catalog/models/fda/biologics-purple-book.json) · Store page: https://www.sandbase.ai/model/fda/biologics-purple-book
