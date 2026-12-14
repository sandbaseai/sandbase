# Hyperliquid Account Ledger API: pricing, parameters and code examples

`hyperliquid/account-ledger` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Money movements and liquidation ledger entries for an address.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account-ledger", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/account-ledger', {'address_param': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/account-ledger", {
  "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/account-ledger", sandbase.Params{
	"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/account-ledger` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$.  |
| `end_time` | number |  | Window end, unix milliseconds (inclusive). Defaults to now.  |
| `start_time` | number |  | Window start, unix milliseconds (inclusive). Either start_time or cursor is required.  |
| `address_param` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |

## Details

Non-funding ledger entries for an address in a time window, oldest first: deposits, withdrawals, transfers, vault flows and liquidation ledger entries, each with the API's full delta.

### When to use

Money movements and liquidation ledger entries for an address. Give start_time and optionally end_time; follow next_cursor as cursor.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/account-ledger" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `address_param` | string | Yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$. |
| `cursor` | string | No | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$. |
| `end_time` | number | No | Window end, unix milliseconds (inclusive). Defaults to now. |
| `start_time` | number | No | Window start, unix milliseconds (inclusive). Either start_time or cursor is required. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "0xab112398e16f586bd2be0bbe490b9c08ca08f86e",
  "count": 4,
  "end_time": 1789913000000,
  "next_cursor": null,
  "observed_at_ms": 1790118570945,
  "rows": [
    {
      "delta": {
        "amount": "5.79",
        "destination": "0xab112398e16f586bd2be0bbe490b9c08ca08f86e",
        "destinationDex": "",
        "fee": "0.0",
        "feeToken": "",
        "nativeTokenFee": "0.0",
        "nonce": 1789902107149,
        "sourceDex": "",
        "token": "USDC",
        "type": "send",
        "usdcValue": "5.79",
        "user": "0xc48d982ebb61fcdf5a5f95f91f9a285532c17d57"
      },
      "hash": "0x8557437891799d4186d00444cfdc2e0202a1005e2c7cbc13291feecb507d772c",
      "time": 1789902107660,
      "type": "send",
      "url": "https://app.hyperliquid.xyz/explorer/tx/0x8557437891799d4186d00444cfdc2e0202a1005e2c7cbc13291feecb507d772c"
    }
  ],
  "start_time": 1789900000000
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/account-ledger.json`](../../../catalog/models/hyperliquid/account-ledger.json) · Store page: https://www.sandbase.ai/model/hyperliquid/account-ledger
