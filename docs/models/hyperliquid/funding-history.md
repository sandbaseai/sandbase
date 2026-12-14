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
  -d '{"model": "hyperliquid/funding-history", "coin": "BTC"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/funding-history', {'coin': 'BTC'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/funding-history", {
  "coin": "BTC"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/funding-history", sandbase.Params{
	"coin": "BTC",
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

The Hyperliquid Funding History API returns historical hourly funding rates and index premiums for a specified perpetual market, sorted oldest first. It requires the market symbol and either a starting unix millisecond timestamp or a continuation cursor, with an optional end timestamp.

### Use cases

- Backtesting funding rate arbitrage and delta-neutral cash-and-carry trading strategies.
- Evaluating historical holding costs for long-term perpetual swap positions.
- Analyzing historical deviations between perpetual mark prices and spot index values via the premium field.
- Plotting historical hourly funding rate trends alongside price chart data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/funding-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin": "BTC", "start_time": 1789509600000}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "coin": "BTC",
  "count": 500,
  "end_time": null,
  "next_cursor": "1791306000021",
  "observed_at_ms": 1797263051720,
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

### Response fields

| Field | Meaning |
|---|---|
| `coin` | The market symbol queried, such as BTC or a DEX-prefixed asset. |
| `count` | The number of funding rate entries returned in the current page. |
| `next_cursor` | Pagination cursor representing the millisecond start time for the next page, or null if no further pages exist. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the response was generated. |
| `rows[].coin` | The market identifier for the specific funding rate record. |
| `rows[].funding_rate` | The hourly funding rate applied for the period, expressed as a decimal string. |
| `rows[].premium` | The average premium between the perpetual mark price and spot index price over the hour, expressed as a decimal string. |
| `rows[].time` | Unix timestamp in milliseconds when the funding rate was applied. |
| `start_time` | Unix millisecond timestamp defining the start of the queried time range. |

### Notes

- Results are paginated up to 500 rows per request, ordered from oldest to newest; pass `next_cursor` as the `cursor` parameter to fetch subsequent pages.
- Time filters `start_time` and `end_time` expect inclusive unix timestamps in milliseconds.
- To view real-time estimates for the upcoming funding period rather than history, use [hyperliquid/predicted-fundings](/apis/hyperliquid/predicted-fundings), or use [hyperliquid/account-funding](/apis/hyperliquid/account-funding) for realized account-level payments.
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/funding-history.json`](../../../catalog/models/hyperliquid/funding-history.json) · Store page: https://www.sandbase.ai/model/hyperliquid/funding-history
