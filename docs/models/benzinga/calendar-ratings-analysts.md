# Benzinga Calendar Ratings Analysts API: pricing, parameters and code examples

`benzinga/calendar-ratings-analysts` · data API · Benzinga · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Use to resolve an analyst by name, or to judge how accurate a particular analyst has been, and to get the id you then pass to calendar/ratings as parameters[analyst_id].

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "benzinga/calendar-ratings-analysts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('benzinga/calendar-ratings-analysts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("benzinga/calendar-ratings-analysts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "benzinga/calendar-ratings-analysts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/benzinga/calendar-ratings-analysts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `firm` | string |  | Firm identifier to restrict to. Set this to list only the analysts working at one research firm.  |
| `page` | number |  | Page offset, limited to 0-100000. Set this only when walking past the first page of the analyst roster.  |
| `fields` | string |  | Comma-separated list of response fields to return. Set it to trim the payload when you only need names and ids and not the ratings_accuracy block.  |
| `analyst` | string |  | Analyst identifier to look up. Set this when you already have an analyst_id from a ratings record and want that analyst's profile and accuracy.  |
| `updated` | number |  | Unix timestamp (UTC); only records updated at or after this are returned, and the sort order follows it. Set this to poll for roster changes since your last sync.  |
| `pageSize` | number |  | Number of analysts to return, limit 1000. Raise it when you want the roster in one call rather than paging.  |
| `firm_name` | string |  | Firm name to match. Use it when the caller names the bank, for example Morgan Stanley, instead of supplying a firm id.  |
| `analyst_name` | string |  | Analyst name to match. Set this when the caller names a person rather than supplying an id; the reference does not say whether matching is exact, so try the full name first.  |

## Details

The roster of analysts who issue ratings, each with their firm and, when present, a rank and ratings_accuracy block of historical hit rates. The docs list the top-level fields; the rank and ratings_accuracy objects are nested and their child attributes are collapsed in the reference.

### When to use

Use to resolve an analyst by name, or to judge how accurate a particular analyst has been, and to get the id you then pass to calendar/ratings as parameters[analyst_id]. For the ratings themselves use calendar/ratings; for the list of firms rather than people use calendar/ratings-firms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/benzinga/calendar-ratings-analysts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page offset, limited to 0-100000. Set this only when walking past the first page of the analyst roster. |
| `pageSize` | number | No | Number of analysts to return, limit 1000. Raise it when you want the roster in one call rather than paging. |
| `fields` | string | No | Comma-separated list of response fields to return. Set it to trim the payload when you only need names and ids and not the ratings_accuracy block. |
| `analyst` | string | No | Analyst identifier to look up. Set this when you already have an analyst_id from a ratings record and want that analyst's profile and accuracy. |
| `analyst_name` | string | No | Analyst name to match. Set this when the caller names a person rather than supplying an id; the reference does not say whether matching is exact, so try the full name first. |
| `firm` | string | No | Firm identifier to restrict to. Set this to list only the analysts working at one research firm. |
| `firm_name` | string | No | Firm name to match. Use it when the caller names the bank, for example Morgan Stanley, instead of supplying a firm id. |
| `updated` | number | No | Unix timestamp (UTC); only records updated at or after this are returned, and the sort order follows it. Set this to poll for roster changes since your last sync. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "analyst_ratings_analyst": [
    {
      "firm_id": "6a99782c09a06000012646d5",
      "firm_name": "StoneX",
      "id": "6ad75eaed20ad83d41b07c3e",
      "name_first": "Alex",
      "name_full": "Alex Lavigne",
      "name_last": "Lavigne",
      "ratings_accuracy": {
        "1m_average_return": "0.0",
        "1m_smart_score": "1.64",
        "1m_stdev": "0.0",
        "1m_success_rate": "0.0",
        "1y_average_return": "-43.31",
        "1y_loss_count": 1,
        "1y_smart_score": "16.98",
        "1y_stdev": "0.0",
        "1y_success_rate": "0.0",
        "2y_average_return": "-43.31",
        "2y_loss_count": 1,
        "2y_smart_score": "13.9",
        "2y_stdev": "0.0",
        "2y_success_rate": "0.0",
        "3m_average_return": "-43.31",
        "3m_loss_count": 1,
        "3m_smart_score": "20.14",
        "3m_stdev": "0.0",
        "3m_success_rate": "0.0",
        "3y_average_return": "-43.31",
        "3y_loss_count": 1,
        "3y_smart_score": "11.37",
        "3y_stdev": "0.0",
        "3y_success_rate": "0.0",
        "9m_average_return": "-43.31",
        "9m_loss_count": 1,
        "9m_smart_score": "17.65",
        "9m_stdev": "0.0",
        "9m_success_rate": "0.0",
        "overall_average_return": "-43.31",
        "overall_avg_return_percentile": "3.78",
        "overall_loss_count": 1,
        "overall_stdev": "0.0",
        "overall_success_rate": "0.0",
        "smart_score": "3.49",
        "total_ratings": 1,
        "total_ratings_percentile": "7.24"
      },
      "updated": 1797168420
    }
  ]
}
```

### Notes

- Data comes from Benzinga and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/benzinga/calendar-ratings-analysts.json`](../../../catalog/models/benzinga/calendar-ratings-analysts.json) · Store page: https://www.sandbase.ai/model/benzinga/calendar-ratings-analysts
