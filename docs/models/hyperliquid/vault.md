# Hyperliquid Vault API: pricing, parameters and code examples

`hyperliquid/vault` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Look up a vault such as HLP by its address.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/vault", "vault_address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/vault', {'vault_address': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/vault", {
  "vault_address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/vault", sandbase.Params{
	"vault_address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/vault` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vault_address` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |
| `include_followers` | boolean |  | Return the follower (depositor) list; off by default because it is large.  |

## Details

Details of one vault: name, leader, description, APR, leader fraction and commission, deposit state, parent/child relationship, portfolio summary per window and optionally its followers.

### When to use

Look up a vault such as HLP by its address. Set include_followers for the depositor list.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/vault" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"vault_address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_followers` | boolean | No | Return the follower (depositor) list; off by default because it is large. |
| `vault_address` | string | Yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "allow_deposits": true,
  "always_close_on_withdraw": false,
  "apr": 0.038488412822806864,
  "description": "This community-owned vault provides liquidity to Hyperliquid through multiple market making strategies, performs liquidations, and accrues platform fees.",
  "follower_count": 100,
  "followers": null,
  "is_closed": false,
  "leader": "0xcccccccccccccccccccccccccccccccccccccccc",
  "leader_commission": 0,
  "leader_fraction": 0.0026656268071982335,
  "max_distributable": 2115075.601132,
  "max_withdrawable": 0,
  "name": "Hyperliquidity Provider (HLP)",
  "observed_at_ms": 1797196935323,
  "portfolio": [
    {
      "account_value": "138406029.8904080093",
      "first_time": 1797107624343,
      "last_time": 1797196934973,
      "pnl": "8378.835142",
      "points": 42,
      "vlm": "0.0",
      "window": "day"
    }
  ],
  "relationship": {
    "child_addresses": [
      "0x010461c14e146ac35fe42271bdc1134ee31c703a"
    ],
    "parent_address": null,
    "type": "parent"
  },
  "url": "https://app.hyperliquid.xyz/vaults/0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
  "vault_address": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/vault.json`](../../../catalog/models/hyperliquid/vault.json) · Store page: https://www.sandbase.ai/model/hyperliquid/vault
