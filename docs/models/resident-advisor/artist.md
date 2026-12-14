# Resident Advisor Artist API: pricing, parameters and code examples

`resident-advisor/artist` · data API · Resident Advisor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have an artist id (from `search` or an event's `artists[].id`), an RA slug, or a pasted `https://ra.co/dj/{slug}` URL and need the profile or upcoming dates.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/artist"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('resident-advisor/artist', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("resident-advisor/artist", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "resident-advisor/artist", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/resident-advisor/artist` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted `https://ra.co/dj/{slug}` URL. Exactly one of `artist_id`, `slug` or `url`.  |
| `slug` | string |  | RA artist url slug, e.g. `jamesaxon` (from `/dj/{slug}`). Pattern: ^[A-Za-z0-9_-]{1,80}$.  |
| `artist_id` | string |  | RA artist id, e.g. `107433`. Pattern: ^[0-9]{1,12}$.  |
| `events_limit` | number |  | Upcoming events to include, default 20.  |

## Details

A Resident Advisor artist profile by numeric id or RA slug: name, image, status, follower and upcoming-event counts, links, country and home area, biography, and up to 20 upcoming events with venue and area time zone.

### When to use

You have an artist id (from `search` or an event's `artists[].id`), an RA slug, or a pasted `https://ra.co/dj/{slug}` URL and need the profile or upcoming dates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/artist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `artist_id` | string | No | RA artist id, e.g. `107433`. Pattern: ^[0-9]{1,12}$. |
| `events_limit` | number | No | Upcoming events to include, default 20. |
| `slug` | string | No | RA artist url slug, e.g. `jamesaxon` (from `/dj/{slug}`). Pattern: ^[A-Za-z0-9_-]{1,80}$. |
| `url` | string | No | A pasted `https://ra.co/dj/{slug}` URL. Exactly one of `artist_id`, `slug` or `url`. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "area": {
    "id": "23",
    "name": "Los Angeles",
    "url_name": "losangeles"
  },
  "biography": {
    "blurb": "Based in Los Angeles, James Axon is a musically studied and deep-digging DJ known for introducing dance floors to new sounds and new music, equally often thr...",
    "content": "James Axon is a DJ, musician, and creator of the LA-based queer underground party Planet Love, as well as a resident on Dublab with his radio show Hearing Co..."
  },
  "country": {
    "code": "US",
    "name": "United States of America"
  },
  "follower_count": 114,
  "id": "107433",
  "image_url": "https://static.ra.co/images/profiles/square/jamesaxon.jpg?dateUpdated=1649162854000",
  "instagram": "https://www.instagram.com/james_axon_",
  "name": "James Axon",
  "observed_at_ms": 1790018820338,
  "slug": "jamesaxon",
  "soundcloud": "https://www.soundcloud.com/jamesaxon",
  "source_url": "https://ra.co/dj/jamesaxon",
  "status": "REGIONAL",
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
  "upcoming_events_count": 1,
  "website": null
}
```

### Notes

- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/artist.json`](../../../catalog/models/resident-advisor/artist.json) · Store page: https://www.sandbase.ai/model/resident-advisor/artist
