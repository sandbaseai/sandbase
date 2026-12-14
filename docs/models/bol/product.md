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

Get public bol.com product details by product id or URL: title, brand, EAN, buy-box EUR price and reference price, seller, delivery promise and shipping cost, availability, rating and review count, category path, specifications and images.

### When to use

Get public bol.com product details by product id or URL: title, brand, EAN, buy-box EUR price and reference price, seller, delivery promise and shipping cost, availability, rating and review count, category path, specifications and images.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bol/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | No | bol.com product id, the number at the end of a product URL (1004004012362052). Pattern: ^[0-9]{10,20}$. |
| `url` | string | No | HTTPS bol.com product URL (/nl/nl/p/{slug}/{id}/). Supply this or product_id. Pattern: ^https://(?:www\.)?bol\.com/(?:nl/be)/(?:nl/fr)/p/[^/?#]+/[0-9]{10,20}/?(?:[?#].*)?$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "availability": "InStock",
  "availability_text": "Op voorraad. Voor 23:59 uur besteld, maandag in huis",
  "available": true,
  "brand": "999 Games",
  "category_path": [
    "Speelgoed"
  ],
  "country": "NL",
  "currency": "EUR",
  "delivery_date": "2026-10-26",
  "ean": "8717249196235",
  "id": "1004004012362052",
  "images": [
    "https://media.s-bol.com/3n2QVp1KOz2n/mZmwlAR/1133x1200.jpg"
  ],
  "list_price": 44.99,
  "list_price_label": "Adviesprijs",
  "observed_at_ms": 1792807200000,
  "price": 34.99,
  "rating": 4.7,
  "review_count": 1300,
  "seller": "bol",
  "seller_id": "0",
  "seller_rating": null,
  "shipping_cost": 0,
  "specifications": [
    {
      "group": "Afmetingen & Maten",
      "name": "Verpakkingsgewicht",
      "value": "1.31 kg"
    }
  ],
  "title": "999 Games - Catan - Basisspel - Bordspel - Het populaire handelsspel - 15+ spellenprijzen wereldwijd - Gezelschapsspel - Familiespel",
  "url": "https://www.bol.com/nl/nl/p/999games-catan-basisspel/1004004012362052/"
}
```

### Notes

- Data comes from bol.com and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bol/product.json`](../../../catalog/models/bol/product.json) · Store page: https://www.sandbase.ai/model/bol/product
