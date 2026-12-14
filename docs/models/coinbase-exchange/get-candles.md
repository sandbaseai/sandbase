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
  -d '{"model": "coinbase-exchange/get-candles", "product_id": "BASE-QUOTE"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('coinbase-exchange/get-candles', {'product_id': 'BASE-QUOTE'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("coinbase-exchange/get-candles", {
  "product_id": "BASE-QUOTE"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "coinbase-exchange/get-candles", sandbase.Params{
	"product_id": "BASE-QUOTE",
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

Historical OHLCV candles for one trading pair (`GET /products/{product_id}/candles`) at 1m, 5m, 15m, 1h, 6h or 1d granularity, oldest first. The exchange serves at most 300 buckets per request, so a wider `start`..`end` range is walked in consecutive 300-bucket windows, up to `max_candles` (default 300, max 3000 = 10 upstream requests) per call; `next_start` continues where the call stopped. Buckets without trades are omitted by the exchange (thin markets return fewer rows than the window length; a `sparse_buckets` warning says so). Values are numbers as the exchange sends them.

### When to use

Backtests and price history, e.g. 1-minute BTC-USD candles between two dates: call with `granularity: 60`, `start`, `end`, `max_candles: 3000`, then follow `next_start` until it is null.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/coinbase-exchange/get-candles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "BASE-QUOTE"}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "candles": [
    {
      "close": 64083.32,
      "high": 65762.78,
      "low": 63641,
      "open": 65051.24,
      "time": 1784851200,
      "time_iso": "2026-07-24T00:00:00Z",
      "volume": 7327.49813634
    }
  ],
  "count": 30,
  "end": "2026-08-22T00:00:00Z",
  "expected_buckets": 30,
  "granularity": 86400,
  "next_start": null,
  "observed_at_ms": 1790268751183,
  "product_id": "BTC-USD",
  "request_count": 1,
  "source_url": "https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=86400&start=2026-07-24T00%3A00%3A00Z&end=2026-08-22T00%3A00%3A00Z",
  "start": "2026-07-24T00:00:00Z"
}
```

### Notes

- Data comes from Coinbase Exchange and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/coinbase-exchange/get-candles.json`](../../../catalog/models/coinbase-exchange/get-candles.json) · Store page: https://www.sandbase.ai/model/coinbase-exchange/get-candles
