# XE Currency Historical Table API: pricing, parameters and code examples

`xe/historical-table` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

What a rate was on a given day, or a whole day's table.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/historical-table", "base": "USD", "date": "2026-09-15"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/historical-table', {'base': 'USD', 'date': '2026-09-15'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xe/historical-table", {
  "base": "USD",
  "date": "2026-09-15"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xe/historical-table", sandbase.Params{
	"base": "USD",
	"date": "2026-09-15",
})
```

Same call via the path form: `POST /v1/api/xe/historical-table` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `base` | string | yes | Base currency code.  |
| `date` | string | yes | Calendar date, YYYY-MM-DD. Pattern: ^\d{4}-\d{2}-\d{2}$.  |
| `quotes` | array |  | Only these quote currencies.  |

## Details

XE's historical rate table for a base currency as of a past date (UTC close, the page's `timestamp` says when): one row per currency with the rate (units per 1 `base`), its inverse and the currency's encyclopedia slug, plus the central-bank policy rates XE lists beside the table. An unknown currency or a date outside XE's series is `not_found`. `quotes` restricts the rows.

### When to use

What a rate was on a given day, or a whole day's table. For a time series of one pair use rate_history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/historical-table" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"base": "USD", "date": "2026-09-15"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `base` | string | Yes | Base currency code. |
| `date` | string | Yes | Calendar date, YYYY-MM-DD. Pattern: ^\d{4}-\d{2}-\d{2}$. |
| `quotes` | array<string> | No | Only these quote currencies. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "base": "USD",
  "central_bank_rates": [
    {
      "currency": "JPY",
      "rate_percent": 1.25,
      "slug": "jpy-japanese-yen"
    }
  ],
  "count": 186,
  "date": "2026-09-15",
  "observed_at_ms": 1797197075965,
  "rate_timestamp": "2026-09-15T16:00:00Z",
  "rates": [
    {
      "currency": "USD",
      "inverse": 1,
      "rate": 1,
      "slug": "usd-us-dollar"
    }
  ],
  "source_url": "https://www.xe.com/en-us/currencytables/?from=USD&date=2026-09-15"
}
```

### Notes

- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/historical-table.json`](../../../catalog/models/xe/historical-table.json) · Store page: https://www.sandbase.ai/model/xe/historical-table
