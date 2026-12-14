# Hyperliquid Recent Trades API: pricing, parameters and code examples

`hyperliquid/recent-trades` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Latest prints for a coin from markets.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/recent-trades", "coin": "ETH"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/recent-trades', {'coin': 'ETH'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/recent-trades", {
  "coin": "ETH"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/recent-trades", sandbase.Params{
	"coin": "ETH",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/recent-trades` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `coin` | string | yes | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$.  |

## Details

Most recent public trades for one market, newest first, with price, size, side, time, transaction hash and counterparties.

### When to use

Latest prints for a coin from markets. For a user's own fills use account_fills.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/recent-trades" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin": "ETH"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coin` | string | Yes | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "coin": "BTC",
  "count": 10,
  "observed_at_ms": 1790118555767,
  "trades": [
    {
      "coin": "BTC",
      "hash": "0x91329d669b63845692ac0444fe0bf70202eb004c3666a32834fb48b95a675e41",
      "px": "86472.0",
      "side": "B",
      "sz": "0.00325",
      "tid": 610637312180163,
      "time": 1790118554051,
      "url": "https://app.hyperliquid.xyz/explorer/tx/0x91329d669b63845692ac0444fe0bf70202eb004c3666a32834fb48b95a675e41",
      "users": [
        "0x785ea23df7740584127b290a695ac766f498317e"
      ]
    }
  ]
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/recent-trades.json`](../../../catalog/models/hyperliquid/recent-trades.json) · Store page: https://www.sandbase.ai/model/hyperliquid/recent-trades
