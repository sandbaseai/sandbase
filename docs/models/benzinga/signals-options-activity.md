# Benzinga Signals Options Activity API: pricing, parameters and code examples

`benzinga/signals-options-activity` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.09 per call · **Modes:** sync

Use for positioning: large directional bets before a catalyst.

## Pricing

- **$0.09 per call** (USD)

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "option_activity": [
    {
      "id": "<id>",
      "date": "<date>",
      "time": "<time>",
      "ticker": "<ticker>",
      "exchange": "<exchange>",
      "underlying_type": "<underlying_type>",
      "underlying_price": "<underlying_price>",
      "option_symbol": "<option_symbol>",
      "put_call": "<put_call>",
      "strike_price": "<strike_price>",
      "date_expiration": "<date_expiration>",
      "option_activity_type": "<option_activity_type>",
      "sentiment": "<sentiment>",
      "aggressor_ind": "<aggressor_ind>",
      "execution_estimate": "<execution_estimate>",
      "price": "<price>",
      "bid": "<bid>",
      "ask": "<ask>",
      "midpoint": "<midpoint>",
      "size": "<size>",
      "cost_basis": "<cost_basis>",
      "trade_count": 0,
      "open_interest": "<open_interest>",
      "volume": "<volume>",
      "description": "<description>",
      "description_extended": "<description_extended>",
      "updated": 0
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
