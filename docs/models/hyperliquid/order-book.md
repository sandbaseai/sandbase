# Hyperliquid Order Book API: pricing, parameters and code examples

`hyperliquid/order-book` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Current liquidity for a coin from markets.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/order-book", "coin": "ETH"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/order-book', {'coin': 'ETH'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/order-book", {
  "coin": "ETH"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/order-book", sandbase.Params{
	"coin": "ETH",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/order-book` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `coin` | string | yes | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$.  |
| `n_sig_figs` | number |  | Aggregate price levels to this many significant figures; omit for full precision.  |

## Details

Returns a Level-2 order book snapshot for a specified Hyperliquid market, showing aggregated price levels, order sizes, and order counts for both bids and asks. It requires a market symbol in the request body and optionally accepts a significant-figure rounding parameter.

### Use cases

- Measuring available liquidity and bid-ask spreads for perpetual contracts or spot pairs.
- Estimating trade slippage and market impact prior to routing order execution.
- Aggregating order book depth to lower precision for order book heatmaps and depth charts.
- Analyzing top-of-book order imbalances between resting buy and sell volumes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/order-book" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin": "ETH"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coin` | string | Yes | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$. |
| `n_sig_figs` | number | No | Aggregate price levels to this many significant figures; omit for full precision. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ask_count": 20,
  "asks": [
    {
      "n": 16,
      "px": "1479.0",
      "sz": "104.9215"
    }
  ],
  "bid_count": 20,
  "bids": [
    {
      "n": 47,
      "px": "1478.9",
      "sz": "309.3858"
    }
  ],
  "coin": "ETH",
  "observed_at_ms": 1797196933642,
  "time": 1797196933244
}
```

### Response fields

| Field | Meaning |
|---|---|
| `coin` | Market symbol for the order book snapshot, such as ETH or a spot pair identifier. |
| `time` | Exchange matching engine timestamp in Unix epoch milliseconds when the order book state was recorded. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the snapshot was captured. |
| `ask_count` | Total number of ask price levels included in the asks array. |
| `asks[].px` | Price level for the ask side represented as a decimal string. |
| `asks[].sz` | Total aggregate base asset quantity offered at this ask price level. |
| `asks[].n` | Number of resting individual orders that compose this ask price level. |
| `bid_count` | Total number of bid price levels included in the bids array. |
| `bids[].px` | Price level for the bid side represented as a decimal string. |
| `bids[].sz` | Total aggregate base asset quantity bid at this price level. |

### Notes

- The coin parameter accepts native perpetuals (e.g., BTC), HIP-3 builder perps (e.g., xyz:TSLA), and spot pairs (e.g., PURR/USDC or @107); available markets can be discovered via [hyperliquid/markets](/apis/hyperliquid/markets).
- Setting n_sig_figs to an integer between 2 and 5 rounds and aggregates prices to the specified number of significant figures; omitting it returns unaggregated precision.
- To analyze market activity against executed volume, pair this depth snapshot with [hyperliquid/recent-trades](/apis/hyperliquid/recent-trades).
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/order-book.json`](../../../catalog/models/hyperliquid/order-book.json) · Store page: https://www.sandbase.ai/model/hyperliquid/order-book
