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

Order book of a StockX product: open ask (or bid) price levels with the number of orders at each level and the size they belong to.

### When to use

Market depth for a product or one size variant. transaction_type ASK lists sell offers, BID lists buy offers. Paginate with page while next_page is set.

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

### Notes

- Data comes from StockX through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-price-levels.json`](../../../catalog/models/stockx/get-price-levels.json) · Store page: https://www.sandbase.ai/model/stockx/get-price-levels
