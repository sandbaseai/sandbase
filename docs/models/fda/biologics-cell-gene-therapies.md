# FDA Biologics Cell Gene Therapies API: pricing, parameters and code examples

`fda/biologics-cell-gene-therapies` · data API · FDA · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Which cell and gene therapies FDA has approved, when, by whom, and when their exclusivities end.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fda/biologics-cell-gene-therapies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fda/biologics-cell-gene-therapies', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fda/biologics-cell-gene-therapies", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fda/biologics-cell-gene-therapies", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fda/biologics-cell-gene-therapies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `skip` | number |  | Skip.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Product, trade, proper name or manufacturer words, e.g. Zolgensma, CAR-T makers like Kite, or autotemcel.  |
| `approved_to` | string |  | Latest first approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `approved_from` | string |  | Earliest first approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API returns FDA Center for Biologics Evaluation and Research (CBER) approved cellular and gene therapy products joined with Biologics License Application (BLA) metadata from the Purple Book. Users can filter results by approval date ranges, search text across product names and manufacturers, or retrieve paginated records.

### Use cases

- Track new cell and gene therapy approvals granted by the FDA in reverse chronological order.
- Identify Biologics License Application (BLA) numbers and application holders for specific gene therapies.
- Monitor orphan drug exclusivity and reference product exclusivity expiration dates for advanced therapies.
- Search for licensed cellular therapy products manufactured by a specific pharmaceutical company.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fda/biologics-cell-gene-therapies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `approved_from` | string | No | Earliest first approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `approved_to` | string | No | Latest first approval date, YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `limit` | number | No | Limit. |
| `query` | string | No | Product, trade, proper name or manufacturer words, e.g. Zolgensma, CAR-T makers like Kite, or autotemcel. |
| `skip` | number | No | Skip. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "content_current_as_of": "2026-10-30",
  "license": {
    "attribution": "Source: U.S. Food and Drug Administration (FDA), Approved Cellular and Gene Therapy Products (CBER) joined to the Purple Book monthly data file. Use does not...",
    "name": "Public domain (U.S. Government work)",
    "url": "https://www.fda.gov/about-fda/about-website/website-policies"
  },
  "next_skip": 25,
  "observed_at_ms": 1797196924439,
  "products": [
    {
      "blas": [
        {
          "applicant": "Ultragenyx Pharmaceutical Inc.",
          "bla_number": "125845",
          "first_approval_date": "2026-09-17",
          "licensure": [
            "Licensed"
          ],
          "orphan_exclusivity_expires": [],
          "proper_name": "rebisufligene etisparvovec-hopf",
          "proprietary_names": [
            "Fayuvi"
          ],
          "reference_product_exclusivity_expires": null
        }
      ],
      "first_approval_date": "2026-09-17",
      "manufacturer": "Ultragenyx Pharmaceutical Inc.",
      "name": "FAYUVI (rebisufligene etisparvovec-hopf)",
      "product_url": "https://www.fda.gov/vaccines-blood-biologics/fayuvi",
      "proper_name": "rebisufligene etisparvovec-hopf",
      "trade_name": "FAYUVI"
    }
  ],
  "purple_book_file_url": "https://www.accessdata.fda.gov/drugsatfda_docs/PurpleBook/2026/purplebook-search-October-data-download.csv",
  "purple_book_release": "2026-10",
  "skip": 0,
  "source_url": "https://www.fda.gov/vaccines-blood-biologics/cellular-gene-therapy-products/approved-cellular-and-gene-therapy-products",
  "total_matching": 55
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_matching` | Total number of cell and gene therapy records matching the query parameters. |
| `next_skip` | The skip offset value to supply in the subsequent request to fetch the next page of results. |
| `products[].name` | Full trade and non-proprietary name combination for the approved therapy. |
| `products[].proper_name` | Official non-proprietary scientific name established for the biologic. |
| `products[].first_approval_date` | Date when the therapy received its initial FDA approval, formatted as YYYY-MM-DD. |
| `products[].product_url` | Official FDA web page URL containing detailed information about the product. |
| `products[].blas[].bla_number` | Unique FDA Biologics License Application tracking identifier string. |
| `products[].blas[].applicant` | Entity or sponsor holding the Biologics License Application. |
| `products[].blas[].reference_product_exclusivity_expires` | Date when reference product exclusivity lapses under the Public Health Service Act, or null if unlisted. |
| `purple_book_release` | Year and month release of the Purple Book data file integrated into the results, formatted as YYYY-MM. |

### Notes

- Dates for 'approved_from' and 'approved_to' must follow the YYYY-MM-DD format.
- Pagination is managed using 'limit' to control batch size and 'skip' to offset records, with 'next_skip' signaling the offset for the next page.
- For broader biologic coverage spanning vaccines, blood products, and CDER biologics, use [fda/biologics-purple-book](/apis/fda/biologics-purple-book).
- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/biologics-cell-gene-therapies.json`](../../../catalog/models/fda/biologics-cell-gene-therapies.json) · Store page: https://www.sandbase.ai/model/fda/biologics-cell-gene-therapies
