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

One StockX product by url_key or UUID: identity, style code, colorway, retail price, release date, market state (lowest ask, highest bid, last sale, 90-day and annual statistics, volatility, price premium) and the same market state per size variant.

### When to use

Price and market check for one known product. Use search_products or browse_products to find the url_key; use the variant ids here for size-level get_sales / get_price_levels.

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

### Notes

- Data comes from StockX through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-product.json`](../../../catalog/models/stockx/get-product.json) · Store page: https://www.sandbase.ai/model/stockx/get-product
