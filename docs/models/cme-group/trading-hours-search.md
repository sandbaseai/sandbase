# CME Group Trading Hours Search API: pricing, parameters and code examples

`cme-group/trading-hours-search` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find CME products (including options, which product_search omits) and their trading hours for a date window in one call, or to discover product ids for trading_hours_by_product.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/trading-hours-search", "from": "2026-10-11"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/trading-hours-search', {'from': '2026-10-11'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/trading-hours-search", {
  "from": "2026-10-11"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/trading-hours-search", sandbase.Params{
	"from": "2026-10-11",
})
```

Same call via the path form: `POST /v1/api/cme-group/trading-hours-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Last calendar day (inclusive); defaults to `from`. At most 366 days after `from`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `from` | string | yes | First calendar day of the window (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `page` | number |  | Page.  |
| `sort` | string |  | Sort.  |
| `query` | string |  | Optional product name or Globex code substring, e.g. 'gold', 'fed funds', 'ES'.  |
| `exchange` | string |  | Exchange code: CBOT, CME, COMEX, DME or NYMEX (trading_hours_holidays.exchanges).  |
| `page_size` | number |  | Page size.  |
| `cleared_as` | string |  | Restrict to futures or to options; both when omitted.  |
| `sub_group_id` | number |  | Sub-group id from trading_hours_holidays.asset_classes[].sub_groups (e.g. 35 = Precious).  |
| `asset_class_id` | number |  | Asset class id from trading_hours_holidays.asset_classes (e.g. 8 = Metals, 1 = Interest Rate).  |
| `sort_ascending` | boolean |  | Sort ascending.  |

## Details

This API returns CME Group futures and options contracts along with their Globex trading-hour event schedules for a specified calendar-date window. It requires a starting date in YYYY-MM-DD format and supports filtering by query text, exchange, asset class, sub-group, and product type. The response includes paginated product details, Globex ticker symbols, and per-day schedules for session events like preopen and open times.

### Use cases

- Checking session open and preopen hours across active contracts for a specific trading day.
- Discovering CME product IDs for options contracts that are omitted from general product search endpoints.
- Auditing modified holiday trading schedules across an entire exchange or asset class.
- Retrieving official contract specification URLs and Globex symbols for market data setup.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/trading-hours-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"from": "2026-10-11"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asset_class_id` | number | No | Asset class id from trading_hours_holidays.asset_classes (e.g. 8 = Metals, 1 = Interest Rate). |
| `cleared_as` | string | No | Restrict to futures or to options; both when omitted. |
| `exchange` | string | No | Exchange code: CBOT, CME, COMEX, DME or NYMEX (trading_hours_holidays.exchanges). |
| `from` | string | Yes | First calendar day of the window (YYYY-MM-DD). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `page` | number | No | Page. |
| `page_size` | number | No | Page size. |
| `query` | string | No | Optional product name or Globex code substring, e.g. 'gold', 'fed funds', 'ES'. |
| `sort` | string | No | Sort. |
| `sort_ascending` | boolean | No | Sort ascending. |
| `sub_group_id` | number | No | Sub-group id from trading_hours_holidays.asset_classes[].sub_groups (e.g. 35 = Precious). |
| `to` | string | No | Last calendar day (inclusive); defaults to `from`. At most 366 days after `from`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "asset_class_id": null,
  "cleared_as": null,
  "count": 20,
  "exchange": null,
  "from": "2026-10-11",
  "next_page": 2,
  "observed_at_ms": 1797196879593,
  "page": 1,
  "page_size": 20,
  "page_total": 201,
  "products": [
    {
      "cleared_as": "Options",
      "contract_spec_url": "https://www.cmegroup.com/markets/interest-rates/stirs/three-month-sofr_contractSpecs_options.html?optionProductId=8849",
      "event_day_count": 1,
      "globex": "SR3",
      "name": "Options on Three-Month SOFR Futures",
      "product_group": "JE",
      "product_id": 8849,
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
          "group_code": "JE"
        }
      ]
    }
  ],
  "query": null,
  "sort": "most-active",
  "sort_ascending": true,
  "source_url": "https://www.cmegroup.com/trading-hours.html",
  "sub_group_id": null,
  "timezone": "America/Chicago",
  "to": "2026-10-11",
  "total": 4003
}
```

### Response fields

| Field | Meaning |
|---|---|
| `products[].product_id` | Internal CME numeric identifier for the product. |
| `products[].name` | Full descriptive name of the futures or options contract. |
| `products[].globex` | Product ticker symbol traded on the CME Globex platform. |
| `products[].cleared_as` | Clearing classification of the instrument, such as Futures or Options. |
| `products[].schedules[].event_date` | Calendar date of the trading session schedule in YYYY-MM-DD format. |
| `products[].schedules[].events[].type` | Type of trading session event, such as preopen or open. |
| `products[].schedules[].events[].at` | ISO 8601 timestamp with timezone offset indicating when the event occurs. |
| `products[].schedules[].events[].trading_date` | Trade date to which transactions during this session are credited (YYYY-MM-DD). |
| `timezone` | Market reference timezone for the event schedules, typically America/Chicago. |
| `total` | Total number of products matching the request filters across all pages. |

### Notes

- Dates must be provided as YYYY-MM-DD strings; `to` defaults to `from` and can span up to 366 days past `from`.
- Results are paginated using `page` and `page_size`, with `next_page` showing the next page number or null when at the end.
- To obtain valid values for `asset_class_id`, `sub_group_id`, and holiday date windows, query [cme-group/trading-hours-holidays](/apis/cme-group/trading-hours-holidays).
- Once a `product_id` is discovered, you can pull detailed product-specific schedules via [cme-group/trading-hours-by-product](/apis/cme-group/trading-hours-by-product).
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/trading-hours-search.json`](../../../catalog/models/cme-group/trading-hours-search.json) · Store page: https://www.sandbase.ai/model/cme-group/trading-hours-search
