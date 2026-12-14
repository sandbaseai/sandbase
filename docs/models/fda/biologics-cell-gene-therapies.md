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

List CBER's approved cellular and gene therapy products, the list FDA maintains, joined to the CBER BLAs in the Purple Book's monthly data file: product and trade name, proper name, manufacturer, FDA product page, first approval date, and per BLA the applicant, proprietary names, licensure, reference product and orphan exclusivity end dates. Newest approval first.

### When to use

Which cell and gene therapies FDA has approved, when, by whom, and when their exclusivities end. A curated subset of purple_book with center CBER, which also lists vaccines, blood products and other CBER biologics.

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

### Notes

- Data comes from FDA and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fda/biologics-cell-gene-therapies.json`](../../../catalog/models/fda/biologics-cell-gene-therapies.json) · Store page: https://www.sandbase.ai/model/fda/biologics-cell-gene-therapies
