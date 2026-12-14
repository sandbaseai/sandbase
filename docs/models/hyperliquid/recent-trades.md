# Hyperliquid Recent Trades API: pricing, parameters and code examples

`hyperliquid/recent-trades` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Latest prints for a coin from markets.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "coin": "ETH",
  "count": 10,
  "observed_at_ms": 1797196934504,
  "trades": [
    {
      "coin": "ETH",
      "hash": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "px": "1479.0",
      "side": "B",
      "sz": "0.052",
      "tid": 676183199790727,
      "time": 1797196934008,
      "url": null,
      "users": [
        "0x0c684f333a7e120bce61383da670bbb0157e82d0"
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
