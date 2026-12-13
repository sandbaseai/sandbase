# StockX Get Price Levels API: pricing, parameters and code examples

`stockx/get-price-levels` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Market depth for a product or one size variant.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/get-price-levels", "id": "featured"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/get-price-levels', {'id': 'featured'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/get-price-levels", {
  "id": "featured"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/get-price-levels", sandbase.Params{
	"id": "featured",
})
```

Same call via the path form: `POST /v1/api/stockx/get-price-levels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$.  |
| `page` | number |  | 1-based page index.  |
| `limit` | number |  | Levels per page (the web app asks for 20).  |
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |
| `variant_id` | string |  | Size variant UUID from get_product; restricts the levels to that size. Pattern: ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$.  |
| `transaction_type` | string |  | Transaction type.  |

## Details

This API retrieves the open order book for a StockX product, detailing active ask (sell) or bid (buy) price levels along with order counts and associated sizes. It requires a product slug or UUID, with optional parameters to filter by size variant, transaction type, and market region.

### Use cases

- Analyzing market depth to evaluate active supply and buyer demand across different price tiers.
- Tracking the distribution of open asks and bids for a specific shoe size variant.
- Estimating the market price impact when purchasing or offloading multiple units of an item.
- Visualizing liquidity and spread between buyers and sellers for collectible goods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/get-price-levels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "featured"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |
| `id` | string | Yes | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$. |
| `limit` | number | No | Levels per page (the web app asks for 20). |
| `page` | number | No | 1-based page index. |
| `transaction_type` | string | No | Transaction type. |
| `variant_id` | string | No | Size variant UUID from get_product; restricts the levels to that size. Pattern: ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "0bea8db32c0f541eb144ecfb22dc216381af9ee42b52c46144dd602397621102",
      "capability": "products/get_price_levels",
      "error": {
        "code": "not_found",
        "message": "StockX has no product `featured`",
        "status": 404
      },
      "feedbackRef": "a46UR3Arx3u",
      "feedbackToken": "v1.WyIwYmVhOGRiMzJjMGY1NDFlYjE0NGVjZmIyMmRjMjE2MzgxYWY5ZWU0MmI1MmM0NjE0NGRkNjAyMzk3NjIxMTAyIiwic3RvY2t4LWNvbSIsInByb2R1Y3RzL2dldF9wcmljZV9sZXZlbHMiLDE3OTcxNT...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "stockx-com",
      "providerRequestId": "7bda2c37-3cba-4e4f-9997-9042af4e5548",
      "workflowRunId": "7bda2c37-3cba-4e4f-9997-9042af4e5548"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution metadata, provider status, and response details for the request. |
| `alexandria[].alexandriaId` | Hexadecimal identifier string generated for the execution record. |
| `alexandria[].capability` | The specific capability executed, formatted as 'products/get_price_levels'. |
| `alexandria[].error.code` | Error classification code, such as 'not_found' when the product cannot be located. |
| `alexandria[].error.message` | Human-readable description explaining why the request failed. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 404. |
| `alexandria[].provider` | Identifier string for the upstream service provider. |
| `alexandria[].providerRequestId` | UUID assigned to trace the request within the provider system. |
| `creditsCost` | The number of platform credits consumed by running this operation. |

### Notes

- Specify 'ASK' in `transaction_type` to list open sell orders or 'BID' to list open buy orders.
- To view levels for an individual shoe or apparel size, pass the UUID from [stockx/get-product](/apis/stockx/get-product) into `variant_id`.
- Pagination is controlled using the 1-based `page` index and the `limit` parameter.
- Setting `country` to 'US' returns values in USD, while 'GB' returns values in GBP.
- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-price-levels.json`](../../../catalog/models/stockx/get-price-levels.json) · Store page: https://www.sandbase.ai/model/stockx/get-price-levels
