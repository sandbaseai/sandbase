# Resident Advisor Venue API: pricing, parameters and code examples

`resident-advisor/venue` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a venue id (from `search`, `events[].venue.id`, or a pasted `https://ra.co/clubs/{id}` URL) and need the venue's details or its upcoming events.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/venue"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/venue', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/venue", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/venue", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/resident-advisor/venue` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted `https://ra.co/clubs/{id}` URL. Exactly one of `venue_id` or `url`.  |
| `venue_id` | string |  | RA venue id, e.g. `71292`. Pattern: ^[0-9]{1,12}$.  |
| `events_limit` | number |  | Upcoming events to include, default 20.  |

## Details

This endpoint returns detailed profile information for a Resident Advisor venue, including its address, geographic coordinates, social metrics, and operational status. It also retrieves a list of upcoming events scheduled at the club along with their performing artists. Requests require either a numeric venue ID or a full Resident Advisor club URL.

### Use cases

- Displaying club address, coordinates, and contact details on a nightlife directory.
- Listing scheduled upcoming events and lineups for a specific venue.
- Tracking venue popularity and activity levels through follower counts and annual event totals.
- Verifying whether a specific nightlife venue is currently operational or marked as closed.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/venue" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"venue_id": "71292"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `events_limit` | number | No | Upcoming events to include, default 20. |
| `url` | string | No | A pasted `https://ra.co/clubs/{id}` URL. Exactly one of `venue_id` or `url`. |
| `venue_id` | string | No | RA venue id, e.g. `71292`. Pattern: ^[0-9]{1,12}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "1271 Myrtle Ave; Brooklyn, NY 11221; United States",
  "area": {
    "country_code": "US",
    "currency": "USD",
    "id": "8",
    "name": "New York City",
    "timezone": "America/New_York",
    "url_name": "newyorkcity"
  },
  "capacity": null,
  "event_count_this_year": 534,
  "follower_count": 6981,
  "id": "71292",
  "is_closed": false,
  "latitude": 40.697974,
  "live": true,
  "logo_url": "https://static.ra.co/images/clubs/us-bossanovacivicclub.jpg?dateUpdated=1783975242130",
  "longitude": -73.927965,
  "name": "Bossa Nova Civic Club",
  "observed_at_ms": 1797262583473,
  "phone": null,
  "photo_url": "https://static.ra.co/images/clubs/lg/dscf1612.jpeg?dateUpdated=1783975242130",
  "source_url": "https://ra.co/clubs/71292",
  "upcoming_events": [
    {
      "artists": [
        {
          "id": "57952",
          "name": "Mario Polanco"
        }
      ],
      "cost_display": "10",
      "date": "2026-12-14",
      "end_time": "2026-12-15T04:00:00",
      "id": "2598479",
      "is_ticketed": false,
      "source_url": "https://ra.co/events/2598479",
      "start_time": "2026-12-14T19:00:00",
      "timezone": "America/New_York",
      "title": "Telemetry presents: TELEPORT",
      "venue": {
        "area": {
          "country_code": "US",
          "currency": "USD",
          "id": "8",
          "name": "New York City",
          "timezone": "America/New_York",
          "url_name": "newyorkcity"
        },
        "id": "71292",
        "name": "Bossa Nova Civic Club",
        "source_url": "https://ra.co/clubs/71292"
      }
    }
  ],
  "website": "http://bossanovacivicclub.com"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The unique numeric identifier for the venue. |
| `is_closed` | A boolean indicating whether the venue is marked as permanently or temporarily closed. |
| `latitude` | The geographic latitude coordinate of the venue in decimal degrees. |
| `longitude` | The geographic longitude coordinate of the venue in decimal degrees. |
| `area.timezone` | The IANA time zone identifier for the venue's local area (for example, "America/New_York"). |
| `event_count_this_year` | The total number of events hosted or scheduled at the venue in the current calendar year. |
| `follower_count` | The total number of Resident Advisor users following this venue. |
| `upcoming_events[].start_time` | The event start date and local time in ISO 8601 string format without a UTC offset. |
| `upcoming_events[].artists[].name` | The stage name of an artist billed for the upcoming event. |

### Notes

- You must supply exactly one lookup parameter: either `venue_id` (a 1 to 12 digit string) or `url` (formatted as `https://ra.co/clubs/{id}`).
- The `events_limit` parameter sets the maximum number of items returned in `upcoming_events`, with a default of 20.
- Venue IDs can be looked up using [resident-advisor/search](/apis/resident-advisor/search) or extracted from individual listings via [resident-advisor/event](/apis/resident-advisor/event).
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/venue.json`](../../../catalog/models/resident-advisor/venue.json) · Store page: https://www.sandbase.ai/model/resident-advisor/venue
