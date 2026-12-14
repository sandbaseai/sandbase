# Hyperliquid Order Book API: pricing, parameters and code examples

`hyperliquid/order-book` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Current liquidity for a coin from markets.

## Pricing

- **$0.01 per call** (USD)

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

Level-2 order book snapshot for one market: aggregated bid and ask levels with price, size and order count.

### When to use

Current liquidity for a coin from markets. n_sig_figs (2-5) aggregates levels to fewer significant figures.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ask_count": 20,
  "asks": [
    {
      "n": 29,
      "px": "86472.0",
      "sz": "6.87326"
    }
  ],
  "bid_count": 20,
  "bids": [
    {
      "n": 12,
      "px": "86471.0",
      "sz": "71.93741"
    }
  ],
  "coin": "BTC",
  "observed_at_ms": 1790118552063,
  "time": 1790118551558
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/order-book.json`](../../../catalog/models/hyperliquid/order-book.json) · Store page: https://www.sandbase.ai/model/hyperliquid/order-book
