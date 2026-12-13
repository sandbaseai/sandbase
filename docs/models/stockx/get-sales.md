# StockX Get Sales API: pricing, parameters and code examples

`stockx/get-sales` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Recent sale prices for a product or one size.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/get-sales", "id": "featured"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/get-sales', {'id': 'featured'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/get-sales", {
  "id": "featured"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/get-sales", sandbase.Params{
	"id": "featured",
})
```

Same call via the path form: `POST /v1/api/stockx/get-sales` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$.  |
| `first` | number |  | How many recent sales (the web app asks for 20).  |
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |
| `variant_id` | string |  | Size variant UUID from get_product; restricts the sales to that size. Pattern: ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$.  |

## Details

Most recent verified sales of a StockX product (amount, size, time, order type), optionally for one size variant.

### When to use

Recent sale prices for a product or one size. The site exposes only the most recent `first` sales; there is no older-page cursor through the public operations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/get-sales" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "featured"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |
| `first` | number | No | How many recent sales (the web app asks for 20). |
| `id` | string | Yes | Product urlKey (the slug in https://stockx.com/{urlKey}) or product UUID. Pattern: ^[a-z0-9][a-z0-9-]{1,199}$. |
| `variant_id` | string | No | Size variant UUID from get_product; restricts the sales to that size. Pattern: ^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "dbf6bc6b54cb0c036a80394b948e505fcbe35089f5df34329387a5a938863406",
      "capability": "products/get_sales",
      "error": {
        "code": "not_found",
        "message": "StockX has no product `featured`",
        "status": 404
      },
      "feedbackRef": "aiYv-Yndpv9",
      "feedbackToken": "v1.WyJkYmY2YmM2YjU0Y2IwYzAzNmE4MDM5NGI5NDhlNTA1ZmNiZTM1MDg5ZjVkZjM0MzI5Mzg3YTVhOTM4ODYzNDA2Iiwic3RvY2t4LWNvbSIsInByb2R1Y3RzL2dldF9zYWxlcyIsMTc5NzE1MDYxN10.cy...",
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
      "providerRequestId": "fdba61ee-2306-4b4d-b0e9-440f15bd267f",
      "workflowRunId": "fdba61ee-2306-4b4d-b0e9-440f15bd267f"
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
Machine-readable: [`catalog/models/stockx/get-sales.json`](../../../catalog/models/stockx/get-sales.json) · Store page: https://www.sandbase.ai/model/stockx/get-sales
