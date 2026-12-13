# Amazon Brazil Offer API: pricing, parameters and code examples

`amazon-br/offer` · data API · Amazon Brazil · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get the featured buy-box offer for one Amazon.com.br ASIN or product URL: BRL price, list price and discount, stock state and text, seller and shipper, delivery promise and the other-offers summary.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/offer"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-br/offer', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("amazon-br/offer", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "amazon-br/offer", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/amazon-br/offer` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp\|gp/product)/[A-Za-z0-9]{10}(?:[/?#]\|$).  |
| `asin` | string |  | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$.  |
| `include_other_offers` | boolean |  | Also fetch the first page (up to 10) of other sellers' offers. One extra request.  |

## Details

This API retrieves featured buy-box offer details for an item on Amazon.com.br, including BRL pricing, list discounts, stock availability, seller and shipper identities, and delivery estimates. It requires either a 10-character `asin` or a direct Amazon.com.br product `url`. An optional boolean flag allows you to also retrieve the first page of secondary seller offers.

### Use cases

- Track buy-box pricing adjustments, discounts, and winning merchant names on Amazon.com.br.
- Monitor real-time inventory status and stock alert text for specified products.
- Compare the featured buy-box offer against up to 10 secondary merchant listings.
- Verify shipping fulfillment channels and estimated delivery dates across Amazon Brazil listings.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/offer" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$. |
| `include_other_offers` | boolean | No | Also fetch the first page (up to 10) of other sellers' offers. One extra request. |
| `url` | string | No | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp/gp/product)/[A-Za-z0-9]{10}(?:[/?#]/$). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b399395ea65ad4056d2e1538c72bb13e9aefad565abe924b27a3d708db0edfda",
      "capability": "products/offer",
      "error": {
        "code": "missing_option",
        "message": "products/offer requires one of asin or url.",
        "status": 400
      },
      "feedbackRef": "akZPZwsEoR7",
      "feedbackToken": "v1.WyJiMzk5Mzk1ZWE2NWFkNDA1NmQyZTE1MzhjNzJiYjEzZTlhZWZhZDU2NWFiZTkyNGIyN2EzZDcwOGRiMGVkZmRhIiwiYW1hem9uLWNvbS1iciIsInByb2R1Y3RzL29mZmVyIiwxNzk3MTY3NzI1XQ.bOj...",
      "provider": "amazon-com-br"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | Array containing execution results, metadata, and offer payloads or error objects. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the execution call. |
| `alexandria[].capability` | The specific capability endpoint executed, such as 'products/offer'. |
| `alexandria[].error.code` | Machine-readable string identifying the error condition when a request fails. |
| `alexandria[].error.message` | Human-readable explanation of why the query could not be completed. |
| `alexandria[].error.status` | Numeric HTTP-style error code returned by the capability processor. |
| `alexandria[].provider` | Identifier of the platform and regional marketplace queried, such as 'amazon-com-br'. |

### Notes

- Requests require either a 10-character `asin` (or ISBN-10) or a standard HTTPS `url` pointing to an Amazon.com.br product page.
- Setting `include_other_offers` to true retrieves up to 10 additional competitor offers from the public drawer in addition to the buy-box offer.
- For static product attributes and specifications without live offer information, consider using [amazon-br/product](/apis/amazon-br/product).
- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/offer.json`](../../../catalog/models/amazon-br/offer.json) · Store page: https://www.sandbase.ai/model/amazon-br/offer
