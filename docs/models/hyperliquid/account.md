# Hyperliquid Account API: pricing, parameters and code examples

`hyperliquid/account` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Positions and liquidation prices for a trader, sub-account or vault address (from recent_trades users, account_fills or a vault).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/account', {'address_param': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/account", {
  "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/account", sandbase.Params{
	"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/account` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `address_param` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |

## Details

Perpetual account state for an address: margin summaries, withdrawable balance and open positions with entry, liquidation price, leverage and cumulative funding.

### When to use

Positions and liquidation prices for a trader, sub-account or vault address (from recent_trades users, account_fills or a vault). An address the chain has never seen is not_found; an empty account is a success with no positions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/account" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
  "cross_maintenance_margin_used": "0.0",
  "cross_margin_summary": {
    "account_value": "45198916.2830799967",
    "total_margin_used": "0.0",
    "total_ntl_pos": "0.0",
    "total_raw_usd": "45198916.2830799967"
  },
  "margin_summary": {
    "account_value": "45199394.1504769996",
    "total_margin_used": "477.867397",
    "total_ntl_pos": "0.0",
    "total_raw_usd": "45199394.1504769996"
  },
  "observed_at_ms": 1790118559561,
  "position_count": 0,
  "positions": [],
  "time": 1790118559212,
  "url": "https://app.hyperliquid.xyz/explorer/address/0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
  "withdrawable": "45198916.2830799967"
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/account.json`](../../../catalog/models/hyperliquid/account.json) · Store page: https://www.sandbase.ai/model/hyperliquid/account
