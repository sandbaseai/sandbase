# Resident Advisor Events API: pricing, parameters and code examples

`resident-advisor/events` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Discover events by city and date; take `area_id` from `areas` and chain each `events[].id` into `event` for tickets.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/events", "area_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/events', {'area_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/events", {
  "area_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/events", sandbase.Params{
	"area_id": 10,
})
```

Same call via the path form: `POST /v1/api/resident-advisor/events` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; use `next_page` from the previous response.  |
| `sort` | string |  | `date`: RA's listing order (listing date, then relevance score, then title). `popularity`: most attending first. Default `date`.  |
| `genre` | string |  | Genre slug from `facets.genres[].slug` (e.g. `techno`, `house`, `disco`). Pattern: ^[a-z0-9-]{1,40}$.  |
| `query` | string |  | Keyword matched against event titles within the area and window.  |
| `area_id` | number | yes | RA area id from `areas` (8 New York City, 34 Berlin, 13 London, 1 Sydney). RA stores area ids as 16-bit integers.  |
| `date_to` | string |  | Last local listing date, inclusive. Default: `date_from` + 7 days; at most 366 days after `date_from`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `date_from` | string |  | First local listing date, YYYY-MM-DD. Default: today (UTC). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `page_size` | number |  | Rows per page, default 20.  |

## Details

The Resident Advisor Events API returns paginated event listings, genre facets, and event-type aggregations for a specified Resident Advisor area and date range. It requires a valid `area_id` and accepts optional filters for dates, genre slugs, keywords, and sorting preferences. Successful responses provide venue details, lineups, promoter information, and attendance counts for matching events.

### Use cases

- Discover upcoming electronic music events across a specific metropolitan area for a given week.
- Filter nightlife events in a city by specific musical genre slugs like techno or house.
- Rank local area events by attendee count to surface the most popular parties.
- Collect event identifiers to query detailed ticket tiers and availability from the event endpoint.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"area_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `area_id` | number | Yes | RA area id from `areas` (8 New York City, 34 Berlin, 13 London, 1 Sydney). RA stores area ids as 16-bit integers. |
| `date_from` | string | No | First local listing date, YYYY-MM-DD. Default: today (UTC). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `date_to` | string | No | Last local listing date, inclusive. Default: `date_from` + 7 days; at most 366 days after `date_from`. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `genre` | string | No | Genre slug from `facets.genres[].slug` (e.g. `techno`, `house`, `disco`). Pattern: ^[a-z0-9-]{1,40}$. |
| `page` | number | No | 1-based page; use `next_page` from the previous response. |
| `page_size` | number | No | Rows per page, default 20. |
| `query` | string | No | Keyword matched against event titles within the area and window. |
| `sort` | string | No | `date`: RA's listing order (listing date, then relevance score, then title). `popularity`: most attending first. Default `date`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "6851af99ed1a53c190ed5929eb8d292be1209cbff1d9b6873c8f4a9bbb71390d",
      "capability": "events/events",
      "error": {
        "code": "not_found",
        "message": "ra.co has no area with id 10",
        "status": 404
      },
      "feedbackRef": "avooFdXvepB",
      "feedbackToken": "v1.WyI2ODUxYWY5OWVkMWE1M2MxOTBlZDU5MjllYjhkMjkyYmUxMjA5Y2JmZjFkOWI2ODczYzhmNGE5YmJiNzEzOTBkIiwicmEtY28iLCJldmVudHMvZXZlbnRzIiwxNzk3MTY4MTkwXQ.3jNkmyZAE_7pTbu...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "ra-co",
      "providerRequestId": "ae5901e2-4d6c-4d94-8b84-123794a7a34d",
      "workflowRunId": "ae5901e2-4d6c-4d94-8b84-123794a7a34d"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | Array containing execution status, results, and provider responses for the requested operation. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the specific API transaction. |
| `alexandria[].capability` | The specific capability invoked for the request, such as `events/events`. |
| `alexandria[].error.code` | String code indicating the category of failure, such as `not_found`. |
| `alexandria[].error.message` | Human-readable description of why the request failed, such as an invalid area identifier. |
| `alexandria[].error.status` | HTTP status code integer representing the outcome of the downstream provider query. |
| `alexandria[].provider` | The identifier of the underlying service provider, such as `ra-co`. |
| `alexandria[].providerRequestId` | UUID tracking the specific request dispatched to the upstream provider. |

### Notes

- Retrieve valid 16-bit integer area identifiers using [resident-advisor/areas](/apis/resident-advisor/areas) before querying events.
- Date parameters `date_from` and `date_to` must match the `YYYY-MM-DD` format, spanning a maximum window of 366 days.
- Pagination is 1-based using `page` and `page_size`, defaulting to 20 events per page.
- Individual event IDs returned by successful queries can be passed into [resident-advisor/event](/apis/resident-advisor/event) to retrieve structured ticket pricing and availability.
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/events.json`](../../../catalog/models/resident-advisor/events.json) · Store page: https://www.sandbase.ai/model/resident-advisor/events
