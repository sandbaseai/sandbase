# EODHD Calendar Ipos API: pricing, parameters and code examples

`eodhd/calendar-ipos` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

List IPO filings, expected listings, and priced deals in a date window worldwide, with price range, offer price, shares, and deal status.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/calendar-ipos"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/calendar-ipos', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/calendar-ipos", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/calendar-ipos", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eodhd/calendar-ipos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | First-trading-date window end, YYYY-MM-DD. Default from plus 7 days. At most 366 days after from, and to needs from.  |
| `from` | string |  | First-trading-date window start, YYYY-MM-DD. Default today.  |

## Details

Records in ipos, not sorted. A deal can appear more than once as it moves from Filed or Expected to Priced. price_from, price_to, offer_price, and shares are 0 when not known yet. An empty list is still billed.

### When to use

List IPO filings, expected listings, and priced deals in a date window worldwide, with price range, offer price, shares, and deal status. A successful call costs 10 Firecrawl credits, including an empty list. Use fundamentals/company on the new ticker once it trades.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/calendar-ipos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | No | First-trading-date window start, YYYY-MM-DD. Default today. |
| `to` | string | No | First-trading-date window end, YYYY-MM-DD. Default from plus 7 days. At most 366 days after from, and to needs from. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "Historical and upcoming IPOs",
  "from": "2026-12-13",
  "ipos": [
    {
      "amended_date": "2026-12-14",
      "code": "TACK.US",
      "currency": null,
      "deal_type": "Expected",
      "exchange": "NYSE",
      "filing_date": "2026-12-14",
      "name": "Amplify ETF Trust",
      "offer_price": 0,
      "price_from": 0,
      "price_to": 0,
      "shares": 0,
      "start_date": "2026-12-14"
    }
  ],
  "to": "2026-12-20",
  "type": "IPOs"
}
```

### Notes

- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/calendar-ipos.json`](../../../catalog/models/eodhd/calendar-ipos.json) · Store page: https://www.sandbase.ai/model/eodhd/calendar-ipos
