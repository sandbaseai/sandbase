# Hyperliquid Account Funding API: pricing, parameters and code examples

`hyperliquid/account-funding` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Realized funding for a trader or vault.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/account-funding", "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/account-funding', {'address_param': '0xdfc24b077bc1425ad1dea75bcb6f8158e10df303'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/account-funding", {
  "address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/account-funding", sandbase.Params{
	"address_param": "0xdfc24b077bc1425ad1dea75bcb6f8158e10df303",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/account-funding` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$.  |
| `end_time` | number |  | Window end, unix milliseconds (inclusive). Defaults to now.  |
| `start_time` | number |  | Window start, unix milliseconds (inclusive). Either start_time or cursor is required.  |
| `address_param` | string | yes | 0x-prefixed 40-hex address (user, sub-account or vault). Case-insensitive; normalized to lowercase in the output. Pattern: ^0x[0-9a-fA-F]{40}$.  |

## Details

Funding payments an address paid or received in a time window, oldest first, with the position size and rate behind each payment.

### When to use

Realized funding for a trader or vault. Give start_time and optionally end_time; follow next_cursor as cursor.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/account-funding" \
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
  "count": 6,
  "end_time": 1787961600000,
  "next_cursor": null,
  "observed_at_ms": 1790118567283,
  "rows": [
    {
      "coin": "ETH",
      "funding_rate": "0.0000120664",
      "hash": "0x0000000000000000000000000000000000000000000000000000000000000000",
      "n_samples": 24,
      "szi": "2.0203208333",
      "time": 1787529600000,
      "usdc": "-1.4227"
    }
  ],
  "start_time": 1787529600000
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/account-funding.json`](../../../catalog/models/hyperliquid/account-funding.json) · Store page: https://www.sandbase.ai/model/hyperliquid/account-funding
