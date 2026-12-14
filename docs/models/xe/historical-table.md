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

This API retrieves XE's historical exchange rate table and associated central bank policy rates for a specified base currency on a given past date. It requires a 3-letter base currency code and a calendar date formatted as YYYY-MM-DD, with an optional filter for specific quote currencies.

### Use cases

- Look up closing cross-currency exchange rates on a specific historical date for tax or financial reporting.
- Retrieve central bank interest rate benchmarks that were active on a target calendar day.
- Extract exchange rates for a customized basket of quote currencies against a fixed base currency on a past date.
- Audit historical accounting entries against officially recorded daily close exchange rates.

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

### Response fields

| Field | Meaning |
|---|---|
| `base` | The 3-letter currency code used as the base reference for all rates. |
| `date` | The target date for the historical rates in YYYY-MM-DD format. |
| `rate_timestamp` | The ISO 8601 UTC timestamp representing the exact market close time for the table. |
| `count` | The total number of currency exchange rate pairs returned in the rates array. |
| `rates[].currency` | The 3-letter currency code of the target quote currency. |
| `rates[].rate` | The exchange rate expressed as the number of quote currency units per 1 unit of the base currency. |
| `rates[].inverse` | The inverse rate expressed as the number of base currency units per 1 unit of the quote currency. |
| `rates[].slug` | The encyclopedia URL slug identifying the currency on XE. |
| `central_bank_rates[].rate_percent` | The official policy interest rate set by the corresponding central bank, expressed as a percentage. |

### Notes

- The date parameter must strictly match the YYYY-MM-DD regular expression format.
- Use the optional quotes array parameter to restrict returned rows to a subset of currency codes.
- If an unknown currency is requested or the date falls outside the available historical dataset, the API returns a not_found error.
- For tracking historical rate movements of a single currency pair over a continuous date range, use [xe/rate-history](/apis/xe/rate-history) instead.
- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/historical-table.json`](../../../catalog/models/xe/historical-table.json) · Store page: https://www.sandbase.ai/model/xe/historical-table
