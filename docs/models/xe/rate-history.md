# XE Currency Rate History API: pricing, parameters and code examples

`xe/rate-history` · data API · XE · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Charting or trend analysis of one pair.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xe/rate-history", "from": "USD", "to": "BRL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('xe/rate-history', {'from': 'USD', 'to': 'BRL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("xe/rate-history", {
  "from": "USD",
  "to": "BRL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "xe/rate-history", sandbase.Params{
	"from": "USD",
	"to": "BRL",
})
```

Same call via the path form: `POST /v1/api/xe/rate-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string | yes | To.  |
| `from` | string | yes | From.  |
| `range` | string |  | How far back from XE's latest point. Default 1M.  |
| `interval` | string |  | One closing value per UTC day (default) or per hour (ranges up to 1M).  |

## Details

A time series of XE's mid-market rate for one pair over the last 1 day to 10 years, decoded from XE's charting API and collapsed to one closing value per UTC day (`interval` day, default) or per hour (`hour`, ranges up to 1M). Points are `{time, rate}` with `rate` in units of `to` per 1 `from`. Ranges: 1D, 1W, 1M, 3M, 6M, 1Y, 2Y, 5Y, 10Y.

### When to use

Charting or trend analysis of one pair. For a single past date across all currencies use historical_table.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/xe/rate-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"from": "USD", "to": "BRL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | Yes | From. |
| `interval` | string | No | One closing value per UTC day (default) or per hour (ranges up to 1M). |
| `range` | string | No | How far back from XE's latest point. Default 1M. |
| `to` | string | Yes | To. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 31,
  "from": "USD",
  "interval": "day",
  "observed_at_ms": 1797197077462,
  "points": [
    {
      "rate": 5.6656677005,
      "time": "2026-11-13T23:00:00Z"
    }
  ],
  "range": "1M",
  "series_timestamp": "2026-12-13T21:24:00Z",
  "source_url": "https://www.xe.com/en-us/currencycharts/?from=USD&to=BRL",
  "to": "BRL"
}
```

### Notes

- Data comes from XE Currency and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/xe/rate-history.json`](../../../catalog/models/xe/rate-history.json) · Store page: https://www.sandbase.ai/model/xe/rate-history
