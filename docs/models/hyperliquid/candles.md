# Hyperliquid Candles API: pricing, parameters and code examples

`hyperliquid/candles` · data API · Hyperliquid · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Price history for a coin from markets.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hyperliquid/candles", "coin": "BTC", "interval": "1h"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('hyperliquid/candles', {'coin': 'BTC', 'interval': '1h'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("hyperliquid/candles", {
  "coin": "BTC",
  "interval": "1h"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "hyperliquid/candles", sandbase.Params{
	"coin": "BTC",
	"interval": "1h",
})
```

Same call via the path form: `POST /v1/api/hyperliquid/candles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `coin` | string | yes | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$.  |
| `cursor` | string |  | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$.  |
| `end_time` | number |  | Window end, unix milliseconds (inclusive). Defaults to now.  |
| `interval` | string | yes | Interval.  |
| `start_time` | number |  | Window start, unix milliseconds (inclusive). Either start_time or cursor is required.  |

## Details

This API returns historical OHLCV (open, high, low, close, volume) candlestick data and trade counts for a single spot or perpetual market, ordered oldest first. It requires a market symbol via the coin parameter, a time interval, and an initial window start using either start_time or cursor.

### Use cases

- Backtesting automated trading strategies against historical price bars.
- Rendering interactive candlestick charts for spot and perpetual markets in a trading interface.
- Calculating technical analysis indicators like moving averages, RSI, and volatility bands.
- Aggregating trading volume and trade execution frequency over discrete timeframes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/hyperliquid/candles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"coin": "BTC", "interval": "1h", "start_time": 1797100000000}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `coin` | string | Yes | Market name as Hyperliquid states it: a native perp such as BTC, a HIP-3 builder perp prefixed with its dex such as xyz:TSLA, or a spot pair such as PURR/USDC or @107. Pattern: ^[A-Za-z0-9@#][A-Za-z0-9:@#._/-]{0,63}$. |
| `cursor` | string | No | next_cursor from the previous page: the millisecond start time of the next page. return it instead of start_time with the same other inputs. Pattern: ^[0-9]{1,16}$. |
| `end_time` | number | No | Window end, unix milliseconds (inclusive). Defaults to now. |
| `interval` | string | Yes | Interval. |
| `start_time` | number | No | Window start, unix milliseconds (inclusive). Either start_time or cursor is required. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "candles": [
    {
      "close": "47649.0",
      "close_time": 1797101999999,
      "high": "47907.0",
      "low": "47625.0",
      "open": "47877.0",
      "open_time": 1797098400000,
      "trades": 16672,
      "volume": "1593.2702"
    }
  ],
  "coin": "BTC",
  "count": 46,
  "end_time": 1797263059868,
  "interval": "1h",
  "next_cursor": null,
  "observed_at_ms": 1797263060081,
  "start_time": 1797100000000
}
```

### Response fields

| Field | Meaning |
|---|---|
| `candles[].open` | The opening price of the candle interval as a numeric string. |
| `candles[].high` | The highest price reached during the candle interval as a numeric string. |
| `candles[].low` | The lowest price reached during the candle interval as a numeric string. |
| `candles[].close` | The final execution price of the candle interval as a numeric string. |
| `candles[].volume` | Total base asset volume transacted during the interval as a numeric string. |
| `candles[].trades` | Total count of trades executed during the candle window. |
| `candles[].open_time` | Unix timestamp in milliseconds marking the start of the candle window. |
| `candles[].close_time` | Unix timestamp in milliseconds marking the end of the candle window. |
| `count` | The number of candle objects returned in the response array. |
| `next_cursor` | Millisecond timestamp string to pass as the cursor in the next request to fetch the next page, or null if no further candles remain. |

### Notes

- Timestamps for start_time, end_time, open_time, and close_time are expressed in unix milliseconds.
- Each page returns up to 5,000 candles; paginate forward by setting cursor to the previous response's next_cursor value.
- To look up valid market identifiers for the coin parameter, use [hyperliquid/markets](/apis/hyperliquid/markets).
- Data comes from Hyperliquid and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/hyperliquid/candles.json`](../../../catalog/models/hyperliquid/candles.json) · Store page: https://www.sandbase.ai/model/hyperliquid/candles
