# Alibaba B2b Specifications API: pricing, parameters and code examples

`alibaba/b2b-specifications` · data API · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read supplier-advertised product specifications as name/value pairs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/b2b-specifications", "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/b2b-specifications', {'url': 'https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/b2b-specifications", {
  "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/b2b-specifications", sandbase.Params{
	"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html",
})
```

Same call via the path form: `POST /v1/api/alibaba/b2b-specifications` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$.  |

## Details

The Alibaba B2b Specifications API extracts supplier-listed technical and physical attributes from an Alibaba product listing. It requires a canonical product detail URL and returns attribute name-and-value pairs exactly as entered by the seller. This endpoint preserves duplicate attribute labels without attempting to normalize or certify the supplier's claims.

### Use cases

- Populate technical specification sheets and comparison tables in procurement platforms.
- Filter bulk supplier catalogs by verified material, capacity, or accessory attributes.
- Standardize raw supplier metadata for ingestion into internal product information management (PIM) systems.
- Verify advertised compliance, dimensions, and manufacturing types prior to issuing requests for quotation (RFQs).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba/b2b-specifications" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "observed_at_ms": 1797150518244,
  "records": [
    {
      "id": "1601651021684",
      "name": "Drinkware Type",
      "value": "MUGS"
    }
  ],
  "source_url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `complete` | Boolean flag indicating whether the specification extraction process ran to completion. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the product specifications were retrieved. |
| `records[]` | Array containing individual specification attribute records for the product. |
| `records[].id` | Numeric product identifier parsed from the product URL as a string. |
| `records[].name` | Label or key for the specification attribute as declared by the supplier. |
| `records[].value` | Value associated with the specification attribute label. |
| `source_url` | Canonical Alibaba product URL processed in the request. |

### Notes

- The url parameter must match the exact pattern ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$ with no query strings or fragment identifiers.
- Attribute labels are not deduplicated; listings with repeated specification keys will yield multiple objects in the records array.
- For core listing data including product titles, categories, and main images, query [alibaba/b2b-product](/apis/alibaba/b2b-product).
- Data comes from Alibaba and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba/b2b-specifications.json`](../../../catalog/models/alibaba/b2b-specifications.json) · Store page: https://www.sandbase.ai/model/alibaba/b2b-specifications
