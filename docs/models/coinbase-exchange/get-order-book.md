# Coinbase Exchange Get Order Book API: pricing, parameters and code examples

`coinbase-exchange/get-order-book` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Liquidity and spread at a point in time; use `depth` to bound the payload.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/get-order-book", "product_id": "BASE-QUOTE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-order-book', {'product_id': 'BASE-QUOTE'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-order-book", {
  "product_id": "BASE-QUOTE"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-order-book", sandbase.Params{
	"product_id": "BASE-QUOTE",
})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/get-order-book` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `depth` | number |  | Maximum price levels per side to return for level 2 (level 1 always has one).  |
| `level` | number |  | 1 = best bid/ask only (default); 2 = aggregated book truncated to `depth`.  |
| `product_id` | string | yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$.  |

## Details

Aggregated order book for one trading pair (`GET /products/{product_id}/book?level=1|2`). Level 1 is the best bid and ask only; level 2 is the full aggregated book (thousands of price levels), truncated client-side to `depth` levels per side, best first. Level 3 (every individual order, ~6 MB) is not exposed.

### When to use

Liquidity and spread at a point in time; use `depth` to bound the payload.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-order-book" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "BASE-QUOTE"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `depth` | number | No | Maximum price levels per side to return for level 2 (level 1 always has one). |
| `level` | number | No | 1 = best bid/ask only (default); 2 = aggregated book truncated to `depth`. |
| `product_id` | string | Yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ask_levels_total": 18058,
  "asks": [
    {
      "num_orders": 1,
      "price": "84509.59",
      "size": "0.11833712"
    }
  ],
  "auction": null,
  "auction_mode": false,
  "bid_levels_total": 22830,
  "bids": [
    {
      "num_orders": 1,
      "price": "84507.92",
      "size": "0.0992"
    }
  ],
  "depth": 3,
  "level": 2,
  "observed_at_ms": 1790268816893,
  "product_id": "BTC-USD",
  "sequence": 136712854999,
  "source_url": "https://api.exchange.coinbase.com/products/BTC-USD/book?level=2",
  "time": "2026-09-24T16:53:34.584522415Z",
  "truncated": true
}
```

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-order-book.json`](../../../catalog/models/coinbase-exchange/get-order-book.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-order-book
