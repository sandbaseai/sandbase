# Hyperliquid Vault API: pricing, parameters and code examples

`hyperliquid/vault` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Look up a vault such as HLP by its address.

## Pricing

- **$0.01 per call** (USD)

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "allow_deposits": true,
  "always_close_on_withdraw": false,
  "apr": 0.032664394177099834,
  "description": "This community-owned vault provides liquidity to Hyperliquid through multiple market making strategies, performs liquidations, and accrues platform fees.",
  "follower_count": 100,
  "followers": null,
  "is_closed": false,
  "leader": "0x677d831aef5328190852e24f13c46cac05f984e7",
  "leader_commission": 0,
  "leader_fraction": 0.001956344504408804,
  "max_distributable": 45198960.23405,
  "max_withdrawable": 0,
  "name": "Hyperliquidity Provider (HLP)",
  "observed_at_ms": 1790118574977,
  "portfolio": [
    {
      "account_value": "184636928.8125460148",
      "first_time": 1790030354424,
      "last_time": 1790118574378,
      "pnl": "14833.844728",
      "points": 58,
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
