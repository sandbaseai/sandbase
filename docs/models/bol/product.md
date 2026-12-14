# bol.com Product API: pricing, parameters and code examples

`bol/product` · data API · bol.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get public bol.com product details by product id or URL: title, brand, EAN, buy-box EUR price and reference price, seller, delivery promise and shipping cost, availability, rating and review count, category path,…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bol/product"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bol/product', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bol/product", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bol/product", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bol/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS bol.com product URL (/nl/nl/p/{slug}/{id}/). Supply this or product_id. Pattern: ^https://(?:www\.)?bol\.com/(?:nl\|be)/(?:nl\|fr)/p/[^/?#]+/[0-9]{10,20}/?(?:[?#].*)?$.  |
| `product_id` | string |  | bol.com product id, the number at the end of a product URL (1004004012362052). Pattern: ^[0-9]{10,20}$.  |

## Details

The bol.com Product API retrieves public product details from bol.com, including title, brand, category hierarchy, current buy-box pricing, and seller information. It also provides product availability, shipping terms, customer ratings, image links, and detailed attribute specifications. To fetch data, provide either a bol.com product ID or a full product page URL.

### Use cases

- Track current buy-box prices and seller assignment for specific bol.com inventory items.
- Monitor stock status and promised delivery dates across monitored product IDs.
- Extract structured technical specifications and category classifications to enrich product catalogs.
- Collect review scores and rating counts to analyze customer sentiment on bol.com listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bol/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "9300000407574438"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | No | bol.com product id, the number at the end of a product URL (1004004012362052). Pattern: ^[0-9]{10,20}$. |
| `url` | string | No | HTTPS bol.com product URL (/nl/nl/p/{slug}/{id}/). Supply this or product_id. Pattern: ^https://(?:www\.)?bol\.com/(?:nl/be)/(?:nl/fr)/p/[^/?#]+/[0-9]{10,20}/?(?:[?#].*)?$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "availability": "InStock",
  "availability_text": "Op voorraad. Voor 23:59 uur besteld, morgen in huis",
  "available": true,
  "brand": "999 Games",
  "category_path": [
    "Speelgoed"
  ],
  "country": "NL",
  "currency": "EUR",
  "delivery_date": "2026-12-15",
  "ean": "8721184280119",
  "id": "9300000407574438",
  "images": [
    "https://media.s-bol.com/YOlE02vVqW50/pZ1KlRX/1416x1500.jpg"
  ],
  "list_price": null,
  "list_price_label": null,
  "observed_at_ms": 1797262618416,
  "price": 44.99,
  "rating": 4.7,
  "review_count": 1369,
  "seller": "bol",
  "seller_id": "0",
  "seller_rating": null,
  "shipping_cost": 0,
  "specifications": [
    {
      "group": "Afmetingen & Maten",
      "name": "Verpakkingsgewicht",
      "value": "1.17 kg"
    }
  ],
  "title": "999 Games - CATAN: Basisspel - Bordspel - Het populaire handelsspel - 15+ spellenprijzen wereldwijd - Gezelschapsspel - Familiespel",
  "url": "https://www.bol.com/nl/nl/p/999-games-catan-basisspel-bordspel-vernieuwde-versie/9300000407574438/"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique numeric bol.com product identifier, represented as a string. |
| `title` | The full title of the product listing as displayed on bol.com. |
| `brand` | The brand name associated with the product. |
| `ean` | The European Article Number (EAN) or barcode associated with the product. |
| `price` | The current buy-box purchase price in the currency specified by the currency field (EUR). |
| `shipping_cost` | The shipping fee charged for standard delivery in the active currency. |
| `availability` | Standardized inventory availability status, such as 'InStock'. |
| `delivery_date` | The promised delivery date formatted as YYYY-MM-DD. |
| `category_path[]` | Ordered list of category breadcrumbs navigating from the root to the specific category. |
| `specifications[].name` | The attribute name within a product specification group, such as 'Verpakkingsgewicht'. |

### Notes

- Requests accept either a numeric 'product_id' (10 to 20 digits) or a canonical 'url' matching the bol.com product URL schema.
- When products are not sold directly by bol.com, 'seller' and 'seller_id' identify the active merchant winning the buy-box.
- To discover product IDs from text queries or keywords, use the [bol/search](/apis/bol/search) API.
- Data comes from bol.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bol/product.json`](../../../catalog/models/bol/product.json) · Store page: https://www.sandbase.ai/model/bol/product
