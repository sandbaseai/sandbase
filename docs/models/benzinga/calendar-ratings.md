# Benzinga Calendar Ratings API: pricing, parameters and code examples

`benzinga/calendar-ratings` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Use for how analysts have moved on a stock: upgrades, downgrades, initiations and target changes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/calendar-ratings"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/calendar-ratings', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/calendar-ratings", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/calendar-ratings", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/calendar-ratings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page offset, 0 to 100000.  |
| `fields` | string |  | Comma-separated response fields to return, or * for every field including ratings_accuracy. Available: id, date, time, ticker, exchange, name, currency, action_pt, action_company, rating_current, pt_current,…  |
| `pagesize` | number |  | Records to return. Limit 1000.  |
| `simplify` | boolean |  | Collapse ratings to standardized categories.  |
| `parameters[date]` | string |  | A single date, YYYY-MM-DD, as shorthand when date_from and date_to would be the same. Leave unset to get the latest ratings.  |
| `parameters[action]` | string |  | Ratings action to filter to, matched against action_company.  |
| `parameters[date_to]` | string |  | Latest rating date, YYYY-MM-DD.  |
| `parameters[firm_id]` | string |  | Comma-separated firm ids. Take them from the id field of calendar/ratings-firms, or the firm_id on a rating, to keep to one research firm's coverage.  |
| `parameters[tickers]` | string |  | Comma-separated ticker symbols, maximum 50.  |
| `parameters[updated]` | number |  | Unix timestamp. Returns records updated at or after it, for polling deltas.  |
| `parameters[date_from]` | string |  | Earliest rating date, YYYY-MM-DD.  |
| `parameters[analyst_id]` | string |  | Comma-separated analyst ids. Take them from the id field of calendar/ratings-analysts, or the analyst_id on a rating, to follow one analyst's calls.  |
| `parameters[importance]` | number |  | Minimum importance level, matched as greater than or equal to the value given. Raise it when the caller only wants the notable calls.  |

## Details

Analyst upgrades, downgrades, initiations and price target changes, each carrying the analyst and firm ids that the roster capabilities resolve. Price targets arrive as strings.

### When to use

Use for how analysts have moved on a stock: upgrades, downgrades, initiations and target changes. Filter by parameters[analyst_id] or parameters[firm_id] to follow one analyst or firm. It carries the ratings, not the reasoning behind them.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/calendar-ratings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fields` | string | No | Comma-separated response fields to return, or * for every field including ratings_accuracy. Available: id, date, time, ticker, exchange, name, currency, action_pt, action_company, rating_current, pt_current, rating_prior, pt_prior, pt_pct_change, url, url_calendar, url_news, analyst, analyst_id, analyst_name, firm_id, ratings_accuracy, importance, notes, updated. Set it to trim the payload when you only need the rating and target. |
| `parameters[tickers]` | string | No | Comma-separated ticker symbols, maximum 50. |
| `parameters[analyst_id]` | string | No | Comma-separated analyst ids. Take them from the id field of calendar/ratings-analysts, or the analyst_id on a rating, to follow one analyst's calls. |
| `parameters[firm_id]` | string | No | Comma-separated firm ids. Take them from the id field of calendar/ratings-firms, or the firm_id on a rating, to keep to one research firm's coverage. |
| `parameters[action]` | string | No | Ratings action to filter to, matched against action_company. |
| `parameters[date]` | string | No | A single date, YYYY-MM-DD, as shorthand when date_from and date_to would be the same. Leave unset to get the latest ratings. |
| `parameters[date_from]` | string | No | Earliest rating date, YYYY-MM-DD. |
| `parameters[date_to]` | string | No | Latest rating date, YYYY-MM-DD. |
| `parameters[importance]` | number | No | Minimum importance level, matched as greater than or equal to the value given. Raise it when the caller only wants the notable calls. |
| `simplify` | boolean | No | Collapse ratings to standardized categories. |
| `parameters[updated]` | number | No | Unix timestamp. Returns records updated at or after it, for polling deltas. |
| `page` | number | No | Page offset, 0 to 100000. |
| `pagesize` | number | No | Records to return. Limit 1000. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ratings": [
    {
      "action_company": "Maintains",
      "action_pt": "Lowers",
      "adjusted_pt_current": "55.00",
      "adjusted_pt_prior": "60.00",
      "analyst": "Jefferies",
      "analyst_id": "58a724eb43eaaa00011d80c5",
      "analyst_name": "Chris LaFemina",
      "currency": "USD",
      "date": "2026-12-11",
      "exchange": "NYSE",
      "firm_id": "6065ca27a93f970001f2c7fe",
      "id": "6b1c67d3a0c589620658092f",
      "importance": 3,
      "name": "Alcoa",
      "notes": "",
      "pt_current": "55.0000",
      "pt_pct_change": "-8.33",
      "pt_prior": "60.0000",
      "rating_current": "Buy",
      "rating_prior": "Buy",
      "ticker": "AA",
      "time": "16:14:59",
      "updated": 1797023722,
      "url": "https://www.benzinga.com/quote/AA/analyst-ratings",
      "url_calendar": "https://www.benzinga.com/quote/AA/analyst-ratings",
      "url_news": "https://www.benzinga.com/stock-articles/AA/analyst-ratings"
    }
  ]
}
```

### Notes

- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/calendar-ratings.json`](../../../catalog/models/benzinga/calendar-ratings.json) · Store page: https://www.sandbase.ai/model/benzinga/calendar-ratings
