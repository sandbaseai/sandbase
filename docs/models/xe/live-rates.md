# XE Currency Live Rates API: pricing, parameters and code examples

`xe/live-rates` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Many rates against one base in one call.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/live-rates"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/live-rates', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xe/live-rates", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xe/live-rates", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/xe/live-rates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `base` | string |  | Base currency code. Default USD.  |
| `quotes` | array |  | Only these quote currencies, in this order. Each must be a code XE posts.  |

## Details

XE's live mid-market table re-based to one currency: one row per currency with the rate (units of that currency per 1 `base`) and its inverse, sorted by code (about 220 codes including obsolete currencies, metals and crypto). `quotes` restricts the rows to the listed codes.

### When to use

Many rates against one base in one call. For one pair with statistics use convert.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/live-rates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `base` | string | No | Base currency code. Default USD. |
| `quotes` | array<string> | No | Only these quote currencies, in this order. Each must be a code XE posts. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "base": "EUR",
  "count": 4,
  "observed_at_ms": 1791138129597,
  "rate_timestamp": "2026-10-04T10:43:00Z",
  "rate_timestamp_ms": 1791110580000,
  "rates": [
    {
      "currency": "USD",
      "inverse": 0.8881977461,
      "rate": 1.1258754082533018
    }
  ],
  "source_url": "https://www.xe.com/en-us/currencyconverter/convert/?Amount=1&From=EUR&To=USD"
}
```

### Notes

- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/live-rates.json`](../../../catalog/models/xe/live-rates.json) · Store page: https://www.sandbase.ai/model/xe/live-rates
