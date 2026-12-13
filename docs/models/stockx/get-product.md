# StockX Get Product API: pricing, parameters and code examples

`stockx/get-product` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Price and market check for one known product.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/get-product"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/get-product', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/get-product", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/get-product", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/stockx/get-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string |  | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$.  |
| `url` | string |  | Product page URL (https://stockx.com/{urlKey}), alternative to id.  |
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |

## Details

Returns catalog details, market metrics, and size variant data for a single StockX product. It requires either an `id` (the product slug or UUID) or a full product `url`. An optional `country` parameter controls currency and localized market statistics.

### Use cases

- Checking current lowest ask, highest bid, and recent sale prices for a specific item.
- Extracting variant identifiers to query size-specific trade logs or price depth.
- Analyzing historical market metrics such as 90-day volatility and price premiums across sizes.
- Retrieving item specifications including style code, colorway, and original retail price.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/get-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |
| `id` | string | No | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$. |
| `url` | string | No | Product page URL (https://stockx.com/{urlKey}), alternative to id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "3747e2644ffcf2860ae9cbecfac9d4e4de6746a2bce0092ed65a20f02ddec965",
      "capability": "products/get_product",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide `id` (urlKey or UUID) or `url`",
        "status": 400
      },
      "feedbackRef": "ae96JQxU34O",
      "feedbackToken": "v1.WyIzNzQ3ZTI2NDRmZmNmMjg2MGFlOWNiZWNmYWM5ZDRlNGRlNjc0NmEyYmNlMDA5MmVkNjVhMjBmMDJkZGVjOTY1Iiwic3RvY2t4LWNvbSIsInByb2R1Y3RzL2dldF9wcm9kdWN0IiwxNzk3MTUwNjE2XQ...",
      "provider": "stockx-com",
      "providerRequestId": "aea0691c-f0b6-4cc3-85fe-b2303f4eb8cb",
      "workflowRunId": "aea0691c-f0b6-4cc3-85fe-b2303f4eb8cb"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider execution outcomes and operation payloads. |
| `alexandria[].alexandriaId` | Unique hex identifier for the specific operation result. |
| `alexandria[].capability` | The capability invoked by the request, set to `products/get_product`. |
| `alexandria[].error.code` | Error code string identifying why the request failed, such as `invalid_option`. |
| `alexandria[].error.message` | Human-readable description explaining why the provided request parameters were rejected. |
| `alexandria[].error.status` | Numeric HTTP status code corresponding to the error. |
| `alexandria[].provider` | Identifier of the target service provider (`stockx-com`). |
| `alexandria[].workflowRunId` | Unique UUID assigned to the execution workflow run. |
| `creditsCost` | The number of billing credits consumed by the request. |

### Notes

- You must specify either `id` (urlKey slug or UUID matching pattern `^[a-z0-9][a-z0-9-]{1,199}$`) or `url`; omitting both results in an error.
- Supported `country` values include `US` (pricing in USD) and `GB` (pricing in GBP).
- To locate a product's `urlKey` or UUID, query [stockx/search-products](/apis/stockx/search-products) or [stockx/browse-products](/apis/stockx/browse-products).
- Variant identifiers obtained from a successful product response can be passed into [stockx/get-sales](/apis/stockx/get-sales) or [stockx/get-price-levels](/apis/stockx/get-price-levels).
- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-product.json`](../../../catalog/models/stockx/get-product.json) · Store page: https://www.sandbase.ai/model/stockx/get-product
