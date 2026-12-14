# Benzinga Signals Options Activity API: pricing, parameters and code examples

`benzinga/signals-options-activity` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.09 per call · **Modes:** sync

Use for positioning: large directional bets before a catalyst.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.09)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/signals-options-activity"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/signals-options-activity', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/signals-options-activity", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/signals-options-activity", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/signals-options-activity` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page offset.  |
| `pagesize` | number |  | Records to return, limit 1000.  |
| `parameters[id]` | string |  | Benzinga id of one options-activity record. Set it to fetch a single signal you already hold the id for.  |
| `parameters[date]` | string |  | A single date, YYYY-MM-DD.  |
| `parameters[date_to]` | string |  | Latest date, YYYY-MM-DD.  |
| `parameters[tickers]` | string |  | Comma-separated ticker symbols, maximum 50.  |
| `parameters[updated]` | number |  | Unix timestamp. Returns records updated at or after it.  |
| `parameters[date_from]` | string |  | Earliest date, YYYY-MM-DD.  |
| `parameters[date_sort]` | string |  | Date field to sort on. The only documented value is date; set it to read a period in date order.  |

## Details

This endpoint returns unusual or aggressive options trade signals, including contract details, volume, strike price, and assigned sentiment. Requests can be filtered by ticker symbols, specific signal IDs, date ranges, or update timestamps, with optional pagination controls. All queries can run without required parameters or be scoped to up to 50 tickers at once.

### Use cases

- Monitor institutional positioning and aggressive directional bets ahead of corporate earnings announcements.
- Screen for unusually high put or call volume across specific equity tickers or market ETFs.
- Correlate large options sweeps with breaking developments retrieved via [benzinga/news-search](/apis/benzinga/news-search).
- Poll incremental updates on options flow using the updated timestamp parameter to feed real-time trading dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/signals-options-activity" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `parameters[tickers]` | string | No | Comma-separated ticker symbols, maximum 50. |
| `parameters[id]` | string | No | Benzinga id of one options-activity record. Set it to fetch a single signal you already hold the id for. |
| `parameters[date]` | string | No | A single date, YYYY-MM-DD. |
| `parameters[date_from]` | string | No | Earliest date, YYYY-MM-DD. |
| `parameters[date_to]` | string | No | Latest date, YYYY-MM-DD. |
| `parameters[date_sort]` | string | No | Date field to sort on. The only documented value is date; set it to read a period in date order. |
| `parameters[updated]` | number | No | Unix timestamp. Returns records updated at or after it. |
| `page` | number | No | Page offset. |
| `pagesize` | number | No | Records to return, limit 1000. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "option_activity": [
    {
      "date": "2026-12-11",
      "date_expiration": "2028-06-16",
      "exchange": "NASDAQ",
      "id": "6b1c6c89a0c589620658096a",
      "option_activity_type": "TRADE",
      "option_symbol": "MU280616P00470000",
      "put_call": "PUT",
      "sentiment": "BEARISH",
      "strike_price": "470.00",
      "ticker": "MU",
      "time": "16:35:05",
      "trade_count": 1,
      "underlying_type": "STOCK",
      "updated": 1797024905,
      "volume": "100"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `option_activity[].id` | Unique alphanumeric identifier for the individual options activity record. |
| `option_activity[].ticker` | Underlying asset ticker symbol (e.g., MU or QQQ). |
| `option_activity[].option_symbol` | Standard OCC option contract symbol detailing the underlying, expiration date, type, and strike price. |
| `option_activity[].put_call` | Contract type, specified as either PUT or CALL. |
| `option_activity[].strike_price` | Strike price of the option contract, returned as a string formatted to two decimal places. |
| `option_activity[].date_expiration` | Expiration date of the option contract in YYYY-MM-DD format. |
| `option_activity[].volume` | Number of contracts transacted in the reported trade signal, returned as a numeric string. |
| `option_activity[].sentiment` | Directional bias assessed for the trade, such as BEARISH or BULLISH. |
| `option_activity[].option_activity_type` | Classification of the execution type, such as TRADE or SWEEP. |
| `option_activity[].updated` | Unix epoch timestamp in seconds indicating when the signal record was processed or last modified. |

### Notes

- Prices and volume quantities are formatted as strings rather than numeric types in the payload.
- The parameters[tickers] filter accepts up to 50 comma-separated symbols.
- Pagination is controlled using the zero-indexed page parameter and pagesize, which allows a maximum of 1000 records per call.
- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.09 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/signals-options-activity.json`](../../../catalog/models/benzinga/signals-options-activity.json) · Store page: https://www.sandbase.ai/model/benzinga/signals-options-activity
