# Coinbase Exchange Get Product API: pricing, parameters and code examples

`coinbase-exchange/get-product` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Validate a product id or read its tick sizes before interpreting prices and sizes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/get-product", "product_id": "BASE-QUOTE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-product', {'product_id': 'BASE-QUOTE'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-product", {
  "product_id": "BASE-QUOTE"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-product", sandbase.Params{
	"product_id": "BASE-QUOTE",
})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/get-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | string | yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$.  |

## Details

One trading pair's definition (`GET /products/{product_id}`): base and quote currency, price and size increments, minimum order funds, status and trading flags. Unknown ids are `not_found`.

### When to use

Validate a product id or read its tick sizes before interpreting prices and sizes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "BASE-QUOTE"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "auction_mode": false,
  "base_currency": "BTC",
  "base_increment": "0.00000001",
  "cancel_only": false,
  "display_name": "BTC-USD",
  "fx_stablecoin": false,
  "high_bid_limit_percentage": null,
  "id": "BTC-USD",
  "limit_only": false,
  "margin_enabled": false,
  "max_slippage_percentage": "0.02000000",
  "min_market_funds": "1",
  "observed_at_ms": 1790268775997,
  "post_only": false,
  "quote_currency": "USD",
  "quote_increment": "0.01",
  "source_url": "https://api.exchange.coinbase.com/products/BTC-USD",
  "status": "online",
  "status_message": null,
  "trading_disabled": false,
  "url": "https://api.exchange.coinbase.com/products/BTC-USD"
}
```

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-product.json`](../../../catalog/models/coinbase-exchange/get-product.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-product
