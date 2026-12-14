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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "area": {
    "country_code": "US",
    "currency": "USD",
    "id": "8",
    "name": "New York City",
    "timezone": "America/New_York",
    "url_name": "newyorkcity"
  },
  "count": 5,
  "date_from": "2026-09-21",
  "date_to": "2026-09-28",
  "events": [
    {
      "area": {
        "country_code": "US",
        "currency": "USD",
        "id": "8",
        "name": "New York City",
        "timezone": "America/New_York",
        "url_name": "newyorkcity"
      },
      "artists": [
        {
          "id": "107433",
          "name": "James Axon",
          "source_url": "https://ra.co/dj/jamesaxon"
        }
      ],
      "attending": 28,
      "cost_display": "0",
      "date": "2026-09-21",
      "end_time": "2026-09-22T04:00:00",
      "flyer_url": "https://images.ra.co/30a51a6fe404e533624968fe9b0a4e704205a4ca.jpg",
      "genres": [
        {
          "id": "5",
          "name": "Techno",
          "slug": "techno"
        }
      ],
      "id": "2507323",
      "interested_count": 28,
      "is_festival": false,
      "is_pick": true,
      "is_ticketed": false,
      "listing_date": "2026-09-21",
      "live": true,
      "minimum_age": 21,
      "promoters": [
        {
          "id": "156422",
          "name": "TAKE TIME BK"
        }
      ],
      "source_url": "https://ra.co/events/2507323",
      "start_time": "2026-09-21T19:00:00",
      "status": "LIVE",
      "timezone": "America/New_York",
      "title": "TELEPORT: 3 YEARS OF TELEMETRY",
      "venue": {
        "id": "71292",
        "live": true,
        "name": "Bossa Nova Civic Club",
        "source_url": "https://ra.co/clubs/71292"
      }
    }
  ],
  "facets": {
    "event_types": [
      {
        "count": 118,
        "value": 1
      }
    ],
    "genres": [
      {
        "count": 4,
        "label": "Acid",
        "slug": "acid"
      }
    ]
  },
  "genre": null,
  "next_page": 2,
  "observed_at_ms": 1790018862504,
  "page": 1,
  "page_size": 5,
  "query": null,
  "sort": "date",
  "total_results": 263
}
```

### Notes

- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/events.json`](../../../catalog/models/resident-advisor/events.json) · Store page: https://www.sandbase.ai/model/resident-advisor/events
