# Benzinga Calendar Consensus Ratings API: pricing, parameters and code examples

`benzinga/calendar-consensus-ratings` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.06 per call · **Modes:** sync

Use for where analysts stand in aggregate right now on one company.

## Pricing

- **$0.06 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/calendar-consensus-ratings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/calendar-consensus-ratings', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/calendar-consensus-ratings", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/calendar-consensus-ratings", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/calendar-consensus-ratings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `pagesize` | number |  | Records to return. Limit 1000.  |
| `simplify` | boolean |  | Collapse the aggregate to BUY, HOLD and SELL rather than the five-step scale.  |
| `aggregate_type` | string |  | Whether each rating bucket is reported as a count of analysts or as a percentage of them.  |
| `parameters[date_to]` | string |  | Latest date, YYYY-MM-DD.  |
| `parameters[tickers]` | string |  | Exactly one ticker symbol to aggregate for; the endpoint takes a single ticker, not a list. Call once per company.  |
| `parameters[date_from]` | string |  | Earliest date, YYYY-MM-DD.  |

## Details

The analyst consensus for a ticker as counts per rating bucket, plus consensus price targets. When the call names one ticker and a consensus comes back, source_url beside it is that ticker's public price-target page on benzinga.com, to cite beside the figures; it is absent otherwise. Note this endpoint sits outside the calendar family and takes no page parameter.

### When to use

Use for where analysts stand in aggregate right now on one company. For the individual changes that moved the consensus, use calendar/ratings instead.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/calendar-consensus-ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `parameters[tickers]` | string | No | Exactly one ticker symbol to aggregate for; the endpoint takes a single ticker, not a list. Call once per company. |
| `parameters[date_from]` | string | No | Earliest date, YYYY-MM-DD. |
| `parameters[date_to]` | string | No | Latest date, YYYY-MM-DD. |
| `simplify` | boolean | No | Collapse the aggregate to BUY, HOLD and SELL rather than the five-step scale. |
| `aggregate_type` | string | No | Whether each rating bucket is reported as a count of analysts or as a percentage of them. |
| `pagesize` | number | No | Records to return. Limit 1000. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "aggregate_ratings": {
    "ticker": "<ticker>",
    "strong_buy": 0,
    "buy": 0,
    "hold": 0,
    "sell": 0,
    "strong-sell": 0
  }
}
```

### Notes

- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/calendar-consensus-ratings.json`](../../../catalog/models/benzinga/calendar-consensus-ratings.json) · Store page: https://www.sandbase.ai/model/benzinga/calendar-consensus-ratings
