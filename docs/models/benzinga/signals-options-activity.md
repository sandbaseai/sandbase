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

Unusually large or aggressive options orders, each with the contract, the size and premium, the sentiment Benzinga assigns, and where in the spread it filled. Prices and sizes arrive as strings.

### When to use

Use for positioning: large directional bets before a catalyst. It reports orders, not outcomes, and a sweep filled at or above the ask (execution_estimate) is a stronger signal than one at the midpoint.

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

### Notes

- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.09 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/signals-options-activity.json`](../../../catalog/models/benzinga/signals-options-activity.json) · Store page: https://www.sandbase.ai/model/benzinga/signals-options-activity
