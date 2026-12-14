# Hyperliquid Predicted Fundings API: pricing, parameters and code examples

`hyperliquid/predicted-fundings` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Compare upcoming funding across venues or fetch the next Hyperliquid funding for all coins in one call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/predicted-fundings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/predicted-fundings', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/predicted-fundings", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/predicted-fundings", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/hyperliquid/predicted-fundings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `coin` | string |  | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$.  |

## Details

Predicted next funding rate per coin on Hyperliquid alongside Binance and Bybit perps, with each venue's next funding time and interval.

### When to use

Compare upcoming funding across venues or fetch the next Hyperliquid funding for all coins in one call. Pass coin to filter to one market.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/predicted-fundings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coin` | string | No | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 235,
  "observed_at_ms": 1797196933962,
  "rows": [
    {
      "coin": "0G",
      "venues": [
        {
          "funding_interval_hours": 4,
          "funding_rate": "0.00003177",
          "next_funding_time": 1797206400000,
          "venue": "BinPerp"
        }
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
Machine-readable: [`catalog/models/hyperliquid/predicted-fundings.json`](../../../catalog/models/hyperliquid/predicted-fundings.json) · Store page: https://www.sandbase.ai/model/hyperliquid/predicted-fundings
