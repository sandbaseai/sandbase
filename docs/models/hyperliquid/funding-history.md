# Hyperliquid Funding History API: pricing, parameters and code examples

`hyperliquid/funding-history` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Historical funding for a coin from markets.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/funding-history", "coin": "ETH"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/funding-history', {'coin': 'ETH'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/funding-history", {
  "coin": "ETH"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/funding-history", sandbase.Params{
	"coin": "ETH",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/funding-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `coin` | string | yes | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$.  |
| `cursor` | string |  | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$.  |
| `end_time` | number |  | Window end, unix milliseconds (inclusive). Defaults to now.  |
| `start_time` | number |  | Window start, unix milliseconds (inclusive). Either start_time or cursor is required.  |

## Details

Historical hourly funding rates for one perpetual over a time window, oldest first, up to 500 rows per page with a cursor for the next page.

### When to use

Historical funding for a coin from markets. Give start_time (unix ms) and optionally end_time; follow next_cursor as cursor until page.continuation is exhausted.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/funding-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin": "ETH"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coin` | string | Yes | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$. |
| `cursor` | string | No | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$. |
| `end_time` | number | No | Window end, unix milliseconds (inclusive). Defaults to now. |
| `start_time` | number | No | Window start, unix milliseconds (inclusive). Either start_time or cursor is required. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "coin": "BTC",
  "count": 6,
  "end_time": 1789531200000,
  "next_cursor": null,
  "observed_at_ms": 1790118454276,
  "rows": [
    {
      "coin": "BTC",
      "funding_rate": "0.0000091338",
      "premium": "-0.0004269295",
      "time": 1789509600043
    }
  ],
  "start_time": 1789509600000
}
```

### Notes

- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/funding-history.json`](../../../catalog/models/hyperliquid/funding-history.json) · Store page: https://www.sandbase.ai/model/hyperliquid/funding-history
