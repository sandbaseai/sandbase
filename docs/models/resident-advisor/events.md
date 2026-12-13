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

Event listings for one RA area and a local date window (default: today and the next 7 days), page by page. Optional genre slug and title keyword filters, sort by date or by attendance. Each row carries the RA event id, local date and start/end times with the area's IANA time zone, venue, artists, genres, promoters, ticketed flag, promoter-entered display price and attendance counts; the response also carries genre and event-type facets for the window. Availability and structured ticket prices are in `event`.

### When to use

Discover events by city and date; take `area_id` from `areas` and chain each `events[].id` into `event` for tickets.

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

### Notes

- Data comes from Resident Advisor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/events.json`](../../../catalog/models/resident-advisor/events.json) · Store page: https://www.sandbase.ai/model/resident-advisor/events
