# Alibaba B2b Product API: pricing, parameters and code examples

`alibaba/b2b-product` · data API · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read an Alibaba wholesale product title, MOQ, quantity unit, supplier identity and ordered original-resolution gallery image URLs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/b2b-product", "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/b2b-product', {'url': 'https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/b2b-product", {
  "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/b2b-product", sandbase.Params{
	"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html",
})
```

Same call via the path form: `POST /v1/api/alibaba/b2b-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$.  |

## Details

This API retrieves product metadata and ordered gallery image URLs from an Alibaba wholesale product listing. It requires a canonical product detail URL containing the product slug and numeric ID. The returned data includes core listing details such as product title, minimum order quantity, unit of measure, and supplier identity.

### Use cases

- Downloading original-resolution product gallery images for catalog syndication.
- Auditing minimum order quantities and units across competitive wholesale listings.
- Extracting seller names and origin countries for supplier vetting workflows.
- Syncing Alibaba product titles and numeric IDs into internal inventory databases.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba/b2b-product" \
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
  "observed_at_ms": 1797150518857,
  "records": [
    {
      "availability": null,
      "id": "1601651021684",
      "images": [
        "https://sc04.alicdn.com/kf/Haaa86eb7313b4c88bb81be0c6597fdd7o.png"
      ],
      "minimum_order": 100,
      "quantity_unit": "piece",
      "source_country": "CN",
      "supplier_name": "Ningbo Purly Imp. & Exp. Co., Ltd.",
      "title": "Custom Logo Dishwasher Microwave Safe Ceramic Sublimation Mugs 11 Oz Blank Bulk Coffee Mug With Large Handle",
      "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
    }
  ],
  "source_url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `observed_at_ms` | Unix timestamp in milliseconds recording when the product listing data was captured. |
| `records[].id` | Numeric product identifier represented as a string. |
| `records[].title` | Advertised product title as listed on Alibaba. |
| `records[].minimum_order` | Minimum order quantity (MOQ) required to purchase the item. |
| `records[].quantity_unit` | Unit of measurement associated with the minimum order, such as "piece". |
| `records[].source_country` | Two-letter country code representing the location of the supplier. |
| `records[].supplier_name` | Registered business name of the merchant offering the product. |
| `records[].images[]` | Direct URL pointing to an original-resolution gallery image for the product. |
| `records[].availability` | Stock availability status, returning null when stock levels are not explicitly advertised. |

### Notes

- The url parameter must match the pattern ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$ without query parameters or URL fragments.
- If you only have a numeric product ID, construct the URL using an empty slug prefix: https://www.alibaba.com/product-detail/_<id>.html.
- Data comes from Alibaba and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba/b2b-product.json`](../../../catalog/models/alibaba/b2b-product.json) · Store page: https://www.sandbase.ai/model/alibaba/b2b-product
