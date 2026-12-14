# Resident Advisor Events API: pricing, parameters and code examples

`resident-advisor/events` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover events by city and date; take `area_id` from `areas` and chain each `events[].id` into `event` for tickets.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/events", "area_id": 34}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/events', {'area_id': 34})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/events", {
  "area_id": 34
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/events", sandbase.Params{
	"area_id": 34,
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

The Resident Advisor Events API returns paginated listings of electronic music events for a specific geographic area and date range. It requires an area identifier and accepts optional filters for dates, genre slugs, keywords, and sort orders. Each record includes event metadata, associated venues, performing artists, and attendee counts.

### Use cases

- Populate a local nightlife calendar for a specific city like Berlin or London over an upcoming weekend.
- Filter scheduled club nights within an area by electronic subgenres such as techno or ambient.
- Identify the most popular upcoming events in a region by sorting through attendee numbers.
- Retrieve event IDs across an area to query ticket availability and pricing via downstream endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/events" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"area_id": 34}'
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
  "area": {
    "country_code": "DE",
    "currency": "EUR",
    "id": "34",
    "name": "Berlin",
    "timezone": "Europe/Berlin",
    "url_name": "berlin"
  },
  "count": 20,
  "date_from": "2026-12-14",
  "date_to": "2026-12-21",
  "events": [
    {
      "area": {
        "country_code": "DE",
        "currency": "EUR",
        "id": "34",
        "name": "Berlin",
        "timezone": "Europe/Berlin",
        "url_name": "berlin"
      },
      "artists": [
        {
          "id": "96813",
          "name": "Peachlyfe",
          "source_url": "https://ra.co/dj/peachlyfe"
        }
      ],
      "attending": 217,
      "cost_display": null,
      "date": "2026-12-14",
      "end_time": "2026-12-15T08:00:00",
      "flyer_url": "https://images.ra.co/e6865f7b90751359f2716077fc1d460ed3213643.jpg",
      "genres": [
        {
          "id": "5",
          "name": "Techno",
          "slug": "techno"
        }
      ],
      "id": "2588451",
      "interested_count": 217,
      "is_festival": false,
      "is_pick": false,
      "is_ticketed": true,
      "listing_date": "2026-12-14",
      "live": true,
      "minimum_age": null,
      "promoters": [
        {
          "id": "8711",
          "name": "Tresor Club"
        }
      ],
      "source_url": "https://ra.co/events/2588451",
      "start_time": "2026-12-14T23:00:00",
      "status": "LIVE",
      "timezone": "Europe/Berlin",
      "title": "◥◣SINGULARITY◥◣",
      "venue": {
        "id": "5494",
        "live": true,
        "name": "Tresor / Globus",
        "source_url": "https://ra.co/clubs/5494"
      }
    }
  ],
  "facets": {
    "event_types": [
      {
        "count": 123,
        "value": 1
      }
    ],
    "genres": [
      {
        "count": 1,
        "label": "Acid",
        "slug": "acid"
      }
    ]
  },
  "genre": null,
  "next_page": 2,
  "observed_at_ms": 1797262583631,
  "page": 1,
  "page_size": 20,
  "query": null,
  "sort": "date",
  "total_results": 223
}
```

### Response fields

| Field | Meaning |
|---|---|
| `events[].id` | The unique identifier for the Resident Advisor event as a string. |
| `events[].title` | The name or headline title of the event. |
| `events[].start_time` | The event start date and time formatted as an ISO 8601 string in the local time zone. |
| `events[].end_time` | The event end date and time formatted as an ISO 8601 string in the local time zone. |
| `events[].attending` | The total number of users marked as attending or interested in the event. |
| `events[].venue.name` | The name of the venue hosting the event. |
| `events[].artists[].name` | The name of a performing artist or DJ on the event lineup. |
| `events[].is_ticketed` | A boolean indicating whether tickets are being sold for the event. |
| `facets.genres[].slug` | A URL-friendly genre slug representing an available genre facet within the query window. |
| `next_page` | The 1-based index of the next page of results, or null if on the final page. |

### Notes

- Obtain required area IDs using [resident-advisor/areas](/apis/resident-advisor/areas) before querying events.
- Dates must be formatted as YYYY-MM-DD; `date_to` defaults to 7 days after `date_from` and cannot exceed a span of 366 days.
- Pagination is 1-based using `page` and `page_size`, with the subsequent page index indicated by `next_page`.
- For complete ticket breakdowns and tier pricing, pass `events[].id` to [resident-advisor/event](/apis/resident-advisor/event).
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/events.json`](../../../catalog/models/resident-advisor/events.json) · Store page: https://www.sandbase.ai/model/resident-advisor/events
