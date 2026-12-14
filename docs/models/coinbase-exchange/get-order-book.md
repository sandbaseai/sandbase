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
  -d '{"model": "coinbase-exchange/get-order-book", "product_id": "BTC-USD"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-order-book', {'product_id': 'BTC-USD'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-order-book", {
  "product_id": "BTC-USD"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-order-book", sandbase.Params{
	"product_id": "BTC-USD",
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

This API returns the current aggregated order book for a specified trading pair, displaying open bids and asks grouped by price level. It requires a product_id identifier and optionally accepts level and depth parameters to control the depth of returned orders.

### Use cases

- Calculating the instantaneous bid-ask spread and top-of-book liquidity.
- Evaluating price slippage and market impact for large market orders across multiple price tiers.
- Analyzing order book imbalance between aggregate buy and sell interest.
- Checking whether a trading pair is in continuous trading or active auction mode.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-order-book" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "BTC-USD"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `depth` | number | No | Maximum price levels per side to return for level 2 (level 1 always has one). |
| `level` | number | No | 1 = best bid/ask only (default); 2 = aggregated book truncated to `depth`. |
| `product_id` | string | Yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ask_levels_total": 1,
  "asks": [
    {
      "num_orders": 1,
      "price": "47167.55",
      "size": "0.00014898"
    }
  ],
  "auction": null,
  "auction_mode": false,
  "bid_levels_total": 1,
  "bids": [
    {
      "num_orders": 4,
      "price": "47167.54",
      "size": "0.01421102"
    }
  ],
  "depth": 1,
  "level": 1,
  "observed_at_ms": 1797263026725,
  "product_id": "BTC-USD",
  "sequence": 141884125598,
  "source_url": "https://api.exchange.coinbase.com/products/BTC-USD/book?level=1",
  "time": "2026-12-14T15:43:44.593045252Z",
  "truncated": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `product_id` | The canonical uppercase trading pair identifier, such as BTC-USD. |
| `sequence` | An integer sequence number representing the state update counter of the book. |
| `time` | The UTC timestamp of the order book snapshot formatted in ISO 8601. |
| `bids[].price` | The bid offer price expressed as a string in quote currency. |
| `bids[].size` | The aggregate quantity available to buy at this price level in base currency units. |
| `bids[].num_orders` | The total number of individual open orders aggregated at this bid price level. |
| `asks[].price` | The ask offer price expressed as a string in quote currency. |
| `asks[].size` | The aggregate quantity available to sell at this price level in base currency units. |
| `auction_mode` | Boolean indicator showing true if the market is currently undergoing an auction process instead of standard continuous matching. |

### Notes

- The product_id parameter is case-insensitive and requires standard BASE-QUOTE format; available pairs can be checked via [coinbase-exchange/list-products](/apis/coinbase-exchange/list-products).
- Setting level to 1 returns only the best bid and ask, whereas level 2 returns aggregated tiers up to the specified depth value per side.
- All price and size quantities are returned as decimal strings rather than floating-point numbers to preserve numerical precision.
- To view executed transactions rather than open resting liquidity, query [coinbase-exchange/list-trades](/apis/coinbase-exchange/list-trades).
- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-order-book.json`](../../../catalog/models/coinbase-exchange/get-order-book.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-order-book
