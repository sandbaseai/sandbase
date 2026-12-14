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

Search the Purple Book, FDA's database of licensed biological products (CDER and CBER), from its latest monthly data file. One row per BLA: applicant, proper and proprietary names, license types (351(a) reference product, 351(k) biosimilar or interchangeable), the reference product a biosimilar cites, first approval date, date of first licensure, reference product, first interchangeable and orphan exclusivity end dates, whether a patent list was provided, and every licensed presentation with strength, dosage form, route, marketing status and approval dates. Newest first approval first.

### When to use

Biologic loss of exclusivity: when a reference product's 12-year exclusivity ends, which biosimilars and interchangeables cite a reference product, or what a BLA licenses. Use orange_book for small-molecule patents and exclusivities, cell_gene_therapies for CBER's curated cell and gene therapy list, and paragraph_iv_certifications for generic patent challenges. Words match at word starts.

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

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/biologics-purple-book.json`](../../../catalog/models/fda/biologics-purple-book.json) · Store page: https://www.sandbase.ai/model/fda/biologics-purple-book
