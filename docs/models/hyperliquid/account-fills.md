# Hyperliquid Account Fills API: pricing, parameters and code examples

`hyperliquid/account-fills` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Trade and liquidation history for an address.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account-fills", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/account-fills', {'address_param': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/account-fills", {
  "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/account-fills", sandbase.Params{
	"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/account-fills` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$.  |
| `end_time` | number |  | Window end, unix milliseconds (inclusive). Defaults to now.  |
| `start_time` | number |  | Window start, unix milliseconds (inclusive). Either start_time or cursor is required.  |
| `address_param` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |
| `aggregate_by_time` | boolean |  | Combine partial fills of one order at the same time into one row, as the API offers.  |

## Details

Fills for an address in a time window, oldest first, up to 2000 per page; each fill that was a liquidation carries the liquidated user, mark price and method.

### When to use

Trade and liquidation history for an address. Give start_time (unix ms) and optionally end_time; follow next_cursor as cursor. This is the only per-event liquidation record in the public API.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/account-fills" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$. |
| `aggregate_by_time` | boolean | No | Combine partial fills of one order at the same time into one row, as the API offers. |
| `cursor` | string | No | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$. |
| `end_time` | number | No | Window end, unix milliseconds (inclusive). Defaults to now. |
| `start_time` | number | No | Window start, unix milliseconds (inclusive). Either start_time or cursor is required. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "0xab112398e16f586bd2be0bbe490b9c08ca08f86e",
  "count": 6,
  "end_time": 1790101150000,
  "fills": [
    {
      "builder_fee": null,
      "cloid": "0x0000000000000023000001a0ca4e609e",
      "closed_pnl": "0.3784",
      "coin": "ETH",
      "crossed": false,
      "dir": "Close Long",
      "fee": "0.070825",
      "fee_token": "USDC",
      "hash": "0x20db88b15c78ee2a22550444fa32d70201c40096f77c0cfcc4a434041b7cc814",
      "liquidation": null,
      "oid": 553275566228,
      "px": "2752.5",
      "side": "A",
      "start_position": "1.5132",
      "sz": "0.7568",
      "tid": 343569771423886,
      "time": 1790100533456,
      "twap_id": null,
      "url": "https://app.hyperliquid.xyz/explorer/tx/0x20db88b15c78ee2a22550444fa32d70201c40096f77c0cfcc4a434041b7cc814"
    }
  ],
  "liquidation_count": 0,
  "next_cursor": null,
  "observed_at_ms": 1790118563448,
  "start_time": 1790100000000
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/account-fills.json`](../../../catalog/models/hyperliquid/account-fills.json) · Store page: https://www.sandbase.ai/model/hyperliquid/account-fills
