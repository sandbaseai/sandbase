# EODHD Calendar Earnings API: pricing, parameters and code examples

`eodhd/calendar-earnings` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

Find who reports earnings when, or one company's reported and upcoming earnings with actual EPS, consensus estimate, and surprise.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/calendar-earnings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/calendar-earnings', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/calendar-earnings", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/calendar-earnings", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eodhd/calendar-earnings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Report-date window end, YYYY-MM-DD. Default from plus 7 days. Without symbols, to is at most 31 days after from and needs from.  |
| `from` | string |  | Report-date window start, YYYY-MM-DD. Default today.  |
| `symbols` | string |  | Up to 10 tickers, comma-separated without spaces, such as AAPL.US,MSFT.US. Narrows the date window, so set from and to as well.  |

## Details

Records in earnings, one per company and fiscal period. type and description label the response; from and to, or symbols, echo the request. actual is null before the report. difference is 0, not null, when estimate is missing. An empty list is still billed. A 404 means an unknown symbol and costs nothing.

### When to use

Find who reports earnings when, or one company's reported and upcoming earnings with actual EPS, consensus estimate, and surprise. Pass symbols with from and to for a company's history; without symbols the window covers the whole market and to may be at most 31 days after from. A successful call costs 10 Firecrawl credits, including an empty list. Use fundamentals/company for full earnings history and trend.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/calendar-earnings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | No | Report-date window start, YYYY-MM-DD. Default today. |
| `to` | string | No | Report-date window end, YYYY-MM-DD. Default from plus 7 days. Without symbols, to is at most 31 days after from and needs from. |
| `symbols` | string | No | Up to 10 tickers, comma-separated without spaces, such as AAPL.US,MSFT.US. Narrows the date window, so set from and to as well. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "Historical and upcoming Earnings",
  "earnings": [
    {
      "actual": -70.1631,
      "before_after_market": "BeforeMarket",
      "code": "092040.KQ",
      "currency": null,
      "date": "2026-09-30",
      "difference": null,
      "estimate": null,
      "percent": null,
      "report_date": "2026-12-14"
    }
  ],
  "from": "2026-12-13",
  "to": "2026-12-20",
  "type": "Earnings"
}
```

### Notes

- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/calendar-earnings.json`](../../../catalog/models/eodhd/calendar-earnings.json) · Store page: https://www.sandbase.ai/model/eodhd/calendar-earnings
