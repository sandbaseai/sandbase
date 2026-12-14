# StockX Get Price Levels API: pricing, parameters and code examples

`stockx/get-price-levels` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Market depth for a product or one size variant.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "country": "US",
  "currency": "USD",
  "levels": [
    {
      "amount": 160,
      "available_for_flex": false,
      "count": 4,
      "size": "10",
      "variant_id": "019c8c7c-35a4-7d52-80ee-9c35603d6300"
    }
  ],
  "limit": 10,
  "next_page": 2,
  "observed_at_ms": 1791621816352,
  "page": 1,
  "product_id": "air-jordan-1-retro-high-og-royal-2026",
  "resolved_id": "019c8c79-5b21-75a2-adb2-591768ff9b7c",
  "transaction_type": "ASK",
  "variant_id": null
}
```

### Notes

- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-price-levels.json`](../../../catalog/models/stockx/get-price-levels.json) · Store page: https://www.sandbase.ai/model/stockx/get-price-levels
