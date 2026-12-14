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

This endpoint returns a Resident Advisor artist profile containing biography text, social links, location metadata, and a schedule of upcoming events. Requests require exactly one identifier: an RA numeric artist ID, an artist URL slug, or a direct RA artist profile URL. You can also specify the maximum number of upcoming events to include.

### Use cases

- Displaying an artist bio, photo, and home city on a festival lineup or tour roster page.
- Syncing an artist's upcoming gig dates, venues, and ticket status to a personal website calendar.
- Extracting official Instagram, SoundCloud, and website links for an artist found via search.
- Auditing an artist's upcoming tour stops across different cities and timezones.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/resident-advisor/artist" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"artist_id": "107433"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "follower_count": 121,
  "id": "107433",
  "image_url": "https://static.ra.co/images/profiles/square/jamesaxon.jpg?dateUpdated=1649162854000",
  "instagram": "https://www.instagram.com/james_axon_",
  "name": "James Axon",
  "observed_at_ms": 1797262577163,
  "slug": "jamesaxon",
  "soundcloud": "https://www.soundcloud.com/jamesaxon",
  "source_url": "https://ra.co/dj/jamesaxon",
  "status": "REGIONAL",
  "upcoming_events": [
    {
      "artists": [
        {
          "id": "11396",
          "name": "Boris"
        }
      ],
      "cost_display": "$20 - $50",
      "date": "2026-12-26",
      "end_time": "2026-12-27T06:00:00",
      "id": "2581115",
      "is_ticketed": true,
      "source_url": "https://ra.co/events/2581115",
      "start_time": "2026-12-26T22:00:00",
      "timezone": "America/Los_Angeles",
      "title": "SWXCH Year One w/ Boris, Asphodèle, James Axon, Kitty Logic b2b masato",
      "venue": {
        "area": {
          "country_code": "US",
          "currency": "USD",
          "id": "23",
          "name": "Los Angeles",
          "timezone": "America/Los_Angeles",
          "url_name": "losangeles"
        },
        "id": "277350",
        "name": "TBA - Los Angeles (Warehouse)",
        "source_url": null
      }
    }
  ],
  "upcoming_events_count": 2,
  "website": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Unique numeric Resident Advisor identifier for the artist as a string. |
| `slug` | URL path segment for the artist profile on Resident Advisor. |
| `follower_count` | Total number of Resident Advisor member accounts following the artist. |
| `biography.content` | Full text biography of the artist. |
| `country.code` | Two-letter ISO country code of the artist's home country. |
| `upcoming_events_count` | Total count of future events currently listed on RA for this artist. |
| `upcoming_events[].start_time` | Event start date and time formatted in local ISO 8601 (YYYY-MM-DDTHH:MM:SS). |
| `upcoming_events[].venue.name` | Name of the venue hosting the upcoming event. |

### Notes

- Exactly one of `artist_id`, `slug`, or `url` must be supplied in the request.
- `events_limit` sets the number of upcoming performances returned in `upcoming_events` (defaults to 20).
- Artist IDs and slugs can be located using [resident-advisor/search](/apis/resident-advisor/search), and individual event details can be queried via [resident-advisor/event](/apis/resident-advisor/event).
- Data comes from Resident Advisor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/resident-advisor/artist.json`](../../../catalog/models/resident-advisor/artist.json) · Store page: https://www.sandbase.ai/model/resident-advisor/artist
