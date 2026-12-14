# Coinbase Exchange Get Candles API: pricing, parameters and code examples

`coinbase-exchange/get-candles` · data API · Coinbase Exchange · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Backtests and price history, e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "coinbase-exchange/get-candles", "product_id": "BTC-USD"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-candles', {'product_id': 'BTC-USD'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-candles", {
  "product_id": "BTC-USD"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-candles", sandbase.Params{
	"product_id": "BTC-USD",
})
```

Same call via the path form: `POST /v1/api/coinbase-exchange/get-candles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `end` | string |  | Inclusive range end, same forms as `start`. Defaults to now.  |
| `start` | string |  | Inclusive range start: RFC 3339 (`2026-07-24T00:00:00Z`) or a date (`2026-07-24`, midnight UTC). Defaults to `end` minus `max_candles` buckets.  |
| `product_id` | string | yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$.  |
| `granularity` | number |  | Bucket length in seconds: 60, 300, 900, 3600, 21600 or 86400.  |
| `max_candles` | number |  | Upper bound on buckets fetched in this call (300 per upstream request; requests are made sequentially to respect the 10 req/s public limit).  |

## Details

This API returns historical open, high, low, close, and volume (OHLCV) candle data for a specified trading pair across fixed time granularities, sorted in chronological order. It requires a `product_id` trading pair and accepts optional parameters for `granularity`, time range boundaries (`start` and `end`), and `max_candles`.

### Use cases

- Backtesting algorithmic trading strategies against historical price and volume trends.
- Rendering candlestick price charts across supported time intervals such as 1-minute or 1-day frames.
- Calculating technical indicators like moving averages, Bollinger Bands, and RSI over past time ranges.
- Analyzing historical trading activity and price volatility for a specific market between two fixed dates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-candles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "BTC-USD"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `end` | string | No | Inclusive range end, same forms as `start`. Defaults to now. |
| `granularity` | number | No | Bucket length in seconds: 60, 300, 900, 3600, 21600 or 86400. |
| `max_candles` | number | No | Upper bound on buckets fetched in this call (300 per upstream request; requests are made sequentially to respect the 10 req/s public limit). |
| `product_id` | string | Yes | Trading pair id `BASE-QUOTE` as listed by `list_products`, e.g. `BTC-USD`, `USELESS-USD`. Case-insensitive; the canonical upper-case id is returned. Pattern: ^[A-Za-z0-9]{1,20}-[A-Za-z0-9]{1,20}$. |
| `start` | string | No | Inclusive range start: RFC 3339 (`2026-07-24T00:00:00Z`) or a date (`2026-07-24`, midnight UTC). Defaults to `end` minus `max_candles` buckets. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "candles": [
    {
      "close": 46923.7,
      "high": 46923.7,
      "low": 46900.98,
      "open": 46910.51,
      "time": 1797245040,
      "time_iso": "2026-12-14T10:44:00Z",
      "volume": 3.04973571
    }
  ],
  "count": 300,
  "end": "2026-12-14T15:43:00Z",
  "expected_buckets": 300,
  "granularity": 60,
  "next_start": null,
  "observed_at_ms": 1797263026510,
  "product_id": "BTC-USD",
  "request_count": 1,
  "source_url": "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60&start=2026-12-14T10%3A44%3A00Z&end=2026-12-14T15%3A43%3A00Z",
  "start": "2026-12-14T10:44:00Z"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `candles[].time` | Unix timestamp in seconds marking the start of the candle bucket. |
| `candles[].time_iso` | Bucket start timestamp formatted as an ISO 8601 UTC date-time string. |
| `candles[].open` | Price of the first trade executed during the candle bucket. |
| `candles[].high` | Highest trade price recorded within the candle bucket. |
| `candles[].low` | Lowest trade price recorded within the candle bucket. |
| `candles[].close` | Price of the last trade executed during the candle bucket. |
| `candles[].volume` | Total trading volume executed in base currency during the bucket interval. |
| `count` | Total number of candle buckets returned in the current response. |
| `next_start` | ISO 8601 timestamp to use as `start` in the next request to continue reading chronologically, or null if the range is exhausted. |

### Notes

- Supported `granularity` values in seconds are 60 (1m), 300 (5m), 900 (15m), 3600 (1h), 21600 (6h), and 86400 (1d).
- Timestamps for `start` and `end` must be RFC 3339 date-time strings (e.g. `2026-07-24T00:00:00Z`) or UTC dates (`YYYY-MM-DD`).
- Buckets without trading activity are omitted, so illiquid pairs may return fewer candle rows than the duration between `start` and `end` implies.
- Valid trading pair identifiers for `product_id` can be retrieved using [coinbase-exchange/list-products](/apis/coinbase-exchange/list-products).
- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-candles.json`](../../../catalog/models/coinbase-exchange/get-candles.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-candles
