# Hyperliquid Markets API: pricing, parameters and code examples

`hyperliquid/markets` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to discover coin identifiers and read live funding and open interest.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/markets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/markets', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/markets", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/markets", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/hyperliquid/markets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `dex` | string |  | HIP-3 builder dex name (e.g. xyz). Omit for the native dex. Pattern: ^[a-z0-9]{1,12}$.  |
| `coin` | string |  | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$.  |

## Details

Live perpetual markets on Hyperliquid (native dex or one HIP-3 builder dex): metadata plus current mark, oracle and mid prices, hourly funding, open interest and 24h volume for every perp, or for one coin.

### When to use

Start here to discover coin identifiers and read live funding and open interest. Pass dex for a HIP-3 builder dex (from a dex-prefixed coin such as xyz:TSLA). Pass coin to get one market. History is in funding_history and candles.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/markets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coin` | string | No | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$. |
| `dex` | string | No | HIP-3 builder dex name (e.g. xyz). Omit for the native dex. Pattern: ^[a-z0-9]{1,12}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "collateral_token": 0,
  "count": 1,
  "dex": null,
  "markets": [
    {
      "coin": "BTC",
      "day_base_vlm": "31451.84186",
      "day_ntl_vlm": "2705934540.5221138",
      "dex": null,
      "funding": "0.0000125",
      "impact_pxs": [
        "86438.0"
      ],
      "is_delisted": false,
      "margin_mode": null,
      "margin_table_id": 56,
      "mark_px": "86420.0",
      "max_leverage": 40,
      "mid_px": "86438.5",
      "only_isolated": false,
      "open_interest": "46224.83712",
      "oracle_px": "86386.0",
      "premium": "0.0006019494",
      "prev_day_px": "86692.0",
      "sz_decimals": 5,
      "url": "https://app.hyperliquid.xyz/trade/BTC"
    }
  ],
  "observed_at_ms": 1790118449162
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/markets.json`](../../../catalog/models/hyperliquid/markets.json) · Store page: https://www.sandbase.ai/model/hyperliquid/markets
