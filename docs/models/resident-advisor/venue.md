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

A Resident Advisor venue (club) profile: name, address, coordinates, website, capacity, closed flag, follower and event counts, area with IANA time zone and currency, and up to 20 upcoming events listed at the venue.

### When to use

You have a venue id (from `search`, `events[].venue.id`, or a pasted `https://ra.co/clubs/{id}` URL) and need the venue's details or its upcoming events.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/venue" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `events_limit` | number | No | Upcoming events to include, default 20. |
| `url` | string | No | A pasted `https://ra.co/clubs/{id}` URL. Exactly one of `venue_id` or `url`. |
| `venue_id` | string | No | RA venue id, e.g. `71292`. Pattern: ^[0-9]{1,12}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
  "event_count_this_year": 413,
  "follower_count": 6636,
  "id": "71292",
  "is_closed": false,
  "latitude": 40.697974,
  "live": true,
  "logo_url": "https://static.ra.co/images/clubs/us-bossanovacivicclub.jpg?dateUpdated=1783975242130",
  "longitude": -73.927965,
  "name": "Bossa Nova Civic Club",
  "observed_at_ms": 1790018816151,
  "phone": null,
  "photo_url": "https://static.ra.co/images/clubs/lg/dscf1612.jpeg?dateUpdated=1783975242130",
  "source_url": "https://ra.co/clubs/71292",
  "upcoming_events": [
    {
      "artists": [
        {
          "id": "107433",
          "name": "James Axon"
        }
      ],
      "cost_display": "0",
      "date": "2026-09-21",
      "end_time": "2026-09-22T04:00:00",
      "id": "2507323",
      "is_ticketed": false,
      "source_url": "https://ra.co/events/2507323",
      "start_time": "2026-09-21T19:00:00",
      "timezone": "America/New_York",
      "title": "TELEPORT: 3 YEARS OF TELEMETRY",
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

### Notes

- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/venue.json`](../../../catalog/models/resident-advisor/venue.json) · Store page: https://www.sandbase.ai/model/resident-advisor/venue
