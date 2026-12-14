# Nike Product API: pricing, parameters and code examples

`nike/product` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One known style/color or a nike.com/t/ product URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/product"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/product', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/product", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/product", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Url.  |
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |
| `style_color` | string |  | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$.  |
| `include_family` | boolean |  | Include family.  |

## Details

This API retrieves detailed product data for a single Nike item, including pricing, size-level stock availability, images, and descriptions. Requests require either a style-color identifier or a direct Nike product URL, with optional parameters for country, language, and family variants.

### Use cases

- Populating e-commerce catalog pages with product titles, high-resolution images, and HTML descriptions.
- Tracking price drops and discount statuses for specific footwear and apparel items.
- Checking size-specific availability, GTIN codes, and stock levels before initiating orders.
- Retrieving localized size charts and product metadata for international regional storefronts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"style_color": "DR9747-404"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Country. |
| `include_family` | boolean | No | Include family. |
| `language` | string | No | Language. |
| `style_color` | string | No | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$. |
| `url` | string | No | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available": true,
  "brand": "Jordan",
  "color": "Midnight Navy/White/University Blue",
  "colors": [
    {
      "hex": "1F4090",
      "name": "Blue",
      "type": "SIMPLE"
    }
  ],
  "country": "US",
  "description_html": "<div class=\"pi-tier3\"><div class=\"pi-pdpmainbody\"><p><b>&nbsp;</b></p><br><p>You got five seconds? Then you've got time to get your kiddo into these Jordans....",
  "family": null,
  "genders": [
    "BOYS"
  ],
  "global_pid": "1015882102",
  "group_key": "w9HO9jOz",
  "images": [
    "https://secure-images.nike.com/is/image/DotCom/DR9747_404"
  ],
  "language": "en",
  "merch_product_id": "453e6697-c919-5166-a3bc-f931d73d2c09",
  "observed_at_ms": 1797262601844,
  "price": {
    "currency": "USD",
    "current": 51.97,
    "discounted": true,
    "full": 60
  },
  "product_type": "FOOTWEAR",
  "purchase_limit": 10,
  "size_chart_url": "https://www.nike.com/size-fit/kids-footwear",
  "sizes": [
    {
      "available": false,
      "group_label": null,
      "gtin": "00198730769479",
      "label": "2C",
      "localized_label": "2C",
      "sku_id": "547e62cf-60ef-5e7a-a31f-db71e6a3a24a",
      "stock_level": "OOS",
      "style_color": "DR9747-404"
    }
  ],
  "specifications": "",
  "style_code": "DR9747",
  "style_color": "DR9747-404",
  "subtitle": "Baby/Toddler Shoes",
  "title": "Jordan 1 Low Alt",
  "url": "https://www.nike.com/t/jordan-1-low-alt-baby-toddler-shoes-w9HO9jOz/DR9747-404"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `price.current` | Current selling price as a numeric value in the currency specified by price.currency. |
| `price.discounted` | Boolean flag indicating whether the item is discounted below its full retail price. |
| `sizes[].gtin` | Global Trade Item Number associated with the individual size SKU. |
| `sizes[].stock_level` | Inventory status code for the size, such as 'OOS' (out of stock) or 'LOW'. |
| `sizes[].available` | Boolean flag indicating whether the specific size is in stock and purchasable. |
| `colors[].hex` | Six-character hexadecimal color code for a component color of the product. |
| `images[]` | Array of URLs pointing to product images. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the product data was captured. |

### Notes

- Requests must supply either a valid style-color code matching the pattern ^[A-Z0-9]{6,12}-[0-9]{3}$ (such as DR9747-404) or a full Nike product URL.
- Set include_family to true to receive linked variant styles; otherwise, the family field returns null.
- For product discovery across search terms, use [nike/search](/apis/nike/search), or use [nike/availability](/apis/nike/availability) when only stock checks are needed.
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/product.json`](../../../catalog/models/nike/product.json) · Store page: https://www.sandbase.ai/model/nike/product
