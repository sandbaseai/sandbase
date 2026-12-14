# CME Group Trading Hours Holidays API: pricing, parameters and code examples

`cme-group/trading-hours-holidays` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To learn which dates are CME trading holidays and the asset_class_id / sub_group_id / exchange values for trading_hours_search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/trading-hours-holidays"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/trading-hours-holidays', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/trading-hours-holidays", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/trading-hours-holidays", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cme-group/trading-hours-holidays` with the body above minus `model`.

## Details

This endpoint returns the upcoming CME Globex trading holiday schedule, including holiday dates and affected session windows, alongside filter taxonomy for asset classes, sub-groups, and exchanges. It requires no input parameters. Results are strictly forward-looking and cover holidays approximately one year in advance.

### Use cases

- Identifying upcoming CME market closures and modified holiday trading sessions to adjust automated trading operations.
- Extracting asset class and sub-group IDs required for filtering product schedules in trading hours searches.
- Obtaining the exact start and end period dates needed to query product-specific holiday trading schedules.
- Populating dropdown menus and validation lists with supported CME exchange codes and contract types.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/trading-hours-holidays" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "as_of": "2026-12-13T21:21:18.913Z",
  "asset_classes": [
    {
      "id": 2,
      "name": "Agriculture",
      "sub_groups": [
        {
          "id": 1,
          "name": "Commodity Indices"
        }
      ]
    }
  ],
  "cleared_options": [
    {
      "label": "Futures",
      "value": "F"
    }
  ],
  "exchanges": [
    {
      "id": "CBOT",
      "name": "CBOT"
    }
  ],
  "holiday_count": 14,
  "holidays": [
    {
      "date": "2026-09-07",
      "end_period": "2026-09-08",
      "name": "Labor Day",
      "start_period": "2026-09-06"
    }
  ],
  "observed_at_ms": 1797196878961,
  "source_url": "https://www.cmegroup.com/trading-hours.html",
  "timezone": "America/Chicago"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `as_of` | The ISO 8601 UTC timestamp when the holiday schedule was captured. |
| `holiday_count` | The total number of upcoming holiday events included in the response. |
| `holidays[].name` | The standard name of the observed CME holiday. |
| `holidays[].date` | The calendar date of the holiday in YYYY-MM-DD format. |
| `holidays[].start_period` | The start date of the affected trading session window in YYYY-MM-DD format. |
| `holidays[].end_period` | The end date of the affected trading session window in YYYY-MM-DD format. |
| `asset_classes[].id` | Unique integer identifier for the asset class. |
| `asset_classes[].sub_groups[].id` | Unique integer identifier for a specific product sub-group within an asset class. |
| `exchanges[].id` | The short string identifier for the CME exchange division, such as CME, CBOT, or COMEX. |
| `cleared_options[].value` | The code representing the instrument type, such as 'F' for Futures or 'O' for Options. |

### Notes

- The holiday list is forward-looking only (roughly one year out); past holidays are never returned, and non-CME Globex holidays like Columbus Day and Veterans Day are excluded.
- Use the returned `start_period` and `end_period` dates as date inputs when querying [cme-group/trading-hours-by-product](/apis/cme-group/trading-hours-by-product) for product-level schedules.
- The taxonomy values provided in `asset_classes`, `sub_groups`, and `exchanges` supply the filter criteria accepted by [cme-group/trading-hours-search](/apis/cme-group/trading-hours-search).
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/trading-hours-holidays.json`](../../../catalog/models/cme-group/trading-hours-holidays.json) · Store page: https://www.sandbase.ai/model/cme-group/trading-hours-holidays
