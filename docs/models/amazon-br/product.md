# Amazon Brazil Product API: pricing, parameters and code examples

`amazon-br/product` · data API · Amazon Brazil · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get public Amazon.com.br product details by ASIN or URL: title, brand, BRL price and list price, stock text, buy-box seller and shipper ('Vendido por' / 'Enviado por'), rating summary, images, feature bullets,…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/product"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-br/product', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("amazon-br/product", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "amazon-br/product", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/amazon-br/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp\|gp/product)/[A-Za-z0-9]{10}(?:[/?#]\|$).  |
| `asin` | string |  | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$.  |

## Details

The Amazon Brazil Product API retrieves detailed product data from Amazon.com.br, including titles, brands, BRL pricing, stock status, seller information, and specifications. Requests require either a 10-character ASIN or a valid Amazon Brazil product URL.

### Use cases

- Tracking product pricing and stock availability in Brazilian Reais over time.
- Checking whether the buy box is held by Amazon or a third-party merchant.
- Importing product images, features, and technical specifications into a catalog.
- Auditing product variation groupings and listing details on Amazon Brazil.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$. |
| `url` | string | No | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp/gp/product)/[A-Za-z0-9]{10}(?:[/?#]/$). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8055f64f2e0a995617f37de0f1f3de6591e91e8a6de9d6089ebcc58bd62610f9",
      "capability": "products/product",
      "error": {
        "code": "missing_option",
        "message": "products/product requires one of asin or url.",
        "status": 400
      },
      "feedbackRef": "ahIx3Qqk2wO",
      "feedbackToken": "v1.WyI4MDU1ZjY0ZjJlMGE5OTU2MTdmMzdkZTBmMWYzZGU2NTkxZTkxZThhNmRlOWQ2MDg5ZWJjYzU4YmQ2MjYxMGY5IiwiYW1hem9uLWNvbS1iciIsInByb2R1Y3RzL3Byb2R1Y3QiLDE3OTcxNjc3MjVd.V...",
      "provider": "amazon-com-br"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique identifier for the specific execution of the query. |
| `alexandria[].capability` | The specific feature endpoint executed, such as products/product. |
| `alexandria[].provider` | The source platform code targeted by the query, such as amazon-com-br. |
| `alexandria[].feedbackRef` | A short reference string associated with the response execution. |
| `alexandria[].feedbackToken` | An encoded token string used for tracking and feedback submissions. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why a request failed. |
| `alexandria[].error.message` | Human-readable description explaining the cause of the request error. |
| `alexandria[].error.status` | HTTP status code associated with the error condition. |

### Notes

- You must provide either an `asin` (a 10-character alphanumeric string) or a valid Amazon Brazil product `url`; omitting both results in a 400 error.
- To discover ASINs by keyword search before retrieving full details, use [amazon-br/search](/apis/amazon-br/search).
- To inspect alternative marketplace sellers and non-buy-box offers for an ASIN, query [amazon-br/offer](/apis/amazon-br/offer).
- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/product.json`](../../../catalog/models/amazon-br/product.json) · Store page: https://www.sandbase.ai/model/amazon-br/product
