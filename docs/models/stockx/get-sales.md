# StockX Get Sales API: pricing, parameters and code examples

`stockx/get-sales` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Recent sale prices for a product or one size.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "country": "US",
  "currency": "USD",
  "first": 5,
  "observed_at_ms": 1791621805470,
  "product_id": "air-jordan-1-retro-high-og-royal-2026",
  "resolved_id": "019c8c79-5b21-75a2-adb2-591768ff9b7c",
  "sales": [
    {
      "amount": 167,
      "created_at": "2026-10-10T08:36:27.2Z",
      "cursor": "MjAyNi0xMC0xMCAwODozNjoyNw==",
      "order_type": "STANDARD",
      "same_fees": true,
      "size": "10.5",
      "variant_id": "019c8c7c-35a7-793b-92b5-ea0f78326bc8"
    }
  ],
  "variant_id": null
}
```

### Notes

- Data comes from StockX and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/get-sales.json`](../../../catalog/models/stockx/get-sales.json) · Store page: https://www.sandbase.ai/model/stockx/get-sales
