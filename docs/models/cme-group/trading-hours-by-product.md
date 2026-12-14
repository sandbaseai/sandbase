# CME Group Trading Hours by Product API: pricing, parameters and code examples

`cme-group/trading-hours-by-product` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

When you need the open, close or reopen times of specific CME products on specific dates, including holiday schedules and historical dates.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/trading-hours-by-product", "from": "2026-10-11", "product_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/trading-hours-by-product', {'from': '2026-10-11', 'product_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/trading-hours-by-product", {
  "from": "2026-10-11",
  "product_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/trading-hours-by-product", sandbase.Params{
	"from": "2026-10-11",
	"product_id": 10,
})
```

Same call via the path form: `POST /v1/api/cme-group/trading-hours-by-product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Last calendar day of the window (YYYY-MM-DD), inclusive; defaults to `from`. At most 366 days after `from`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `from` | string | yes | First calendar day of the window (YYYY-MM-DD). Past dates are served. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `product_id` | number | yes | CME product id (the same id product_search, contract_specs and futures_quotes use: 305 = 30 Day Fed Funds ZQ, 133 = E-mini S&P 500 ES, 437 = Gold GC, 316 = 10-Year T-Note ZN) or a list of up to 25 ids.  |

## Details

CME Globex trading-hours events (preopen, open, closed and any other session change CME schedules) for one or more products over a calendar-date window, past or future, from CME's trading-hours service. Each product carries one entry per calendar day in the window with the events CME schedules that day: the event type, the trading date the session belongs to (an evening open belongs to the next trading date), the wall-clock time in U.S. Central and an RFC 3339 timestamp with the Central offset. Weekends and regular days are answered too, so a normal trading day shows the regular 16:00 close and 17:00 open rather than a holiday schedule; for a holiday ask for the day before through the day after (trading_hours_holidays gives start_period / end_period).

### When to use

When you need the open, close or reopen times of specific CME products on specific dates, including holiday schedules and historical dates. Get product ids from product_search (futures) or trading_hours_search (futures and options).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/trading-hours-by-product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"from": "2026-10-11", "product_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | Yes | First calendar day of the window (YYYY-MM-DD). Past dates are served. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `product_id` | number | Yes | CME product id (the same id product_search, contract_specs and futures_quotes use: 305 = 30 Day Fed Funds ZQ, 133 = E-mini S&P 500 ES, 437 = Gold GC, 316 = 10-Year T-Note ZN) or a list of up to 25 ids. |
| `to` | string | No | Last calendar day of the window (YYYY-MM-DD), inclusive; defaults to `from`. At most 366 days after `from`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "from": "2026-10-11",
  "has_events": true,
  "missing_product_ids": [],
  "observed_at_ms": 1793970933995,
  "product_count": 1,
  "products": [
    {
      "cleared_as": "Futures",
      "contract_spec_url": "https://www.cmegroup.com/markets/interest-rates/stirs/30-day-federal-fund_contract_specifications.html",
      "event_day_count": 3,
      "globex": "ZQ",
      "name": "30 Day Federal Funds Futures",
      "product_group": "ZQ",
      "product_id": 305,
      "schedules": [
        {
          "event_count": 2,
          "event_date": "2026-10-11",
          "events": [
            {
              "at": "2026-10-11T16:00:00-05:00",
              "time": "16:00",
              "trading_date": "2026-10-12",
              "type": "preopen"
            }
          ],
          "group_code": "ZQ"
        }
      ]
    }
  ],
  "source_url": "https://www.cmegroup.com/trading-hours.html",
  "timezone": "America/Chicago",
  "to": "2026-10-13"
}
```

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/trading-hours-by-product.json`](../../../catalog/models/cme-group/trading-hours-by-product.json) · Store page: https://www.sandbase.ai/model/cme-group/trading-hours-by-product
