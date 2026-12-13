# bol.com Product API: pricing, parameters and code examples

`bol/product` · data API · bol.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get public bol.com product details by product id or URL: title, brand, EAN, buy-box EUR price and reference price, seller, delivery promise and shipping cost, availability, rating and review count, category path,…

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "f4e8cd35c4bef8bbaa265fc7efd24bf0b00f23c4252a2abd12f64247aabd208e",
      "capability": "products/product",
      "error": {
        "code": "missing_option",
        "message": "products/product requires one of product_id or url.",
        "status": 400
      },
      "feedbackRef": "aXBo3REtMt8",
      "feedbackToken": "v1.WyJmNGU4Y2QzNWM0YmVmOGJiYWEyNjVmYzdlZmQyNGJmMGIwMGYyM2M0MjUyYTJhYmQxMmY2NDI0N2FhYmQyMDhlIiwiYm9sLWNvbSIsInByb2R1Y3RzL3Byb2R1Y3QiLDE3OTcxNjc3NDFd.6zhuXwCLU...",
      "provider": "bol-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from bol.com through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bol/product.json`](../../../catalog/models/bol/product.json) · Store page: https://www.sandbase.ai/model/bol/product
