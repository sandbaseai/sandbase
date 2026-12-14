# Particle Advertising Sponsor Segments API: pricing, parameters and code examples

`particle/advertising-sponsor-segments` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to read the actual ad reads for a sponsor, then podcasts/segment/transcript for the words of one.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-sponsor-segments", "id": "betterhelp.com"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-sponsor-segments', {'id': 'betterhelp.com'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-sponsor-segments", {
  "id": "betterhelp.com"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-sponsor-segments", sandbase.Params{
	"id": "betterhelp.com",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-sponsor-segments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `podcast_id` | string |  | Only ads on one show, by slug, id or Apple collection id.  |

## Details

Returns individual podcast advertising segments attributed to a specific sponsor or company reference, ordered newest first. It requires a sponsor identifier, company slug, domain, or ID, with optional filters for show, date range, and result limits. Network promotional segments are excluded from the output.

### Use cases

- Audit recent podcast ad placements and messaging used by a competitor.
- Verify that host-read ad commitments have aired on scheduled episodes.
- Analyze duration and delivery format trends (pre-recorded versus host-read) across an advertiser's campaign.
- Extract isolated segment audio URLs to analyze creative messaging and calls to action.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-sponsor-segments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "betterhelp.com"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Sponsor id, or a company slug, domain, or id: a company reference aggregates across every sponsor linked to it. |
| `podcast_id` | string | No | Only ads on one show, by slug, id or Apple collection id. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "audio_url": "https://cdn.particle.pro/podcast/episode/0bfcbc3e-6739-4d55-85b8-e3bb47b61817/segment/audio/851eaed9-5671-4209-8daf-5975ac82300a.mp3",
      "description": "BetterHelp advertisement featuring Sophia Bush and therapist Sunny Williams discussing women’s pressure to be selfless.",
      "duration_seconds": 64.399,
      "end_line": 482,
      "end_seconds": 1859.995,
      "episode": {
        "id": "McPmxulzKi9jR9sQPpWFz",
        "podcast": {
          "id": "3UMPR12YewP7yaftmZGBKQ",
          "image_url": "https://www.omnycontent.com/d/programs/e73c998e-6e60-432f-8610-ae210140c5b1/7658acf7-1c68-475c-af54-af2500fa9b8b/image.jpg?t=1753286969&size=Large",
          "slug": "true-crime-reality",
          "title": "True Crime Reality"
        },
        "published_at": "2026-12-14T15:00:00Z",
        "slug": "mother-special-ed-teacher-fatally-shot-by-off-duty-customs-officer-in-sf-road-3",
        "title": "Mother, Special Ed Teacher Fatally Shot By Off-Duty Customs Officer In SF Road Rage Incident",
        "web_url": "https://radar.particle.pro/podcasts/true-crime-reality/episodes/mother-special-ed-teacher-fatally-shot-by-off-duty-customs-officer-in-sf-road-3"
      },
      "id": "43C06NtqYO0FOE0PHnlUK2",
      "number": 17,
      "read_type": "PRE_RECORDED",
      "start_line": 468,
      "start_seconds": 1795.596,
      "summary": "Discusses second-guessing and the pressure to do everything.\nEncourages women to consider their own needs.\nPresents therapy as a way to make mindset changes....",
      "title": "BetterHelp Therapy",
      "type": "AD",
      "url": "https://radar.particle.pro/podcasts/true-crime-reality/episodes/mother-special-ed-teacher-fatally-shot-by-off-duty-customs-officer-in-sf-road-3?t=1795.6"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional segments are available beyond the current page. |
| `data[].id` | The unique identifier for the specific ad segment. |
| `data[].audio_url` | A direct URL to the isolated audio file for this ad segment. |
| `data[].read_type` | The method of ad delivery, such as PRE_RECORDED or HOST_READ. |
| `data[].duration_seconds` | The duration of the ad segment measured in seconds. |
| `data[].start_seconds` | The timestamp in seconds from the beginning of the episode where the segment starts. |
| `data[].summary` | A bulleted text summary of the talking points and offers covered in the read. |
| `data[].episode.title` | The title of the podcast episode in which the ad aired. |
| `data[].episode.podcast.title` | The name of the podcast show hosting the episode. |

### Notes

- The `id` parameter accepts a sponsor ID, company slug, domain, or company ID, which aggregates reads across all associated sponsors.
- Date filters `since` and `until` accept ISO 8601 timestamps or dates; a bare date covers the full UTC day.
- Pagination is cursor-based: pass the returned `cursor` value with identical filter parameters into the next request.
- To view full speech transcripts for an ad read, use the segment ID with [particle/podcasts-segment-transcript](/apis/particle/podcasts-segment-transcript).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-sponsor-segments.json`](../../../catalog/models/particle/advertising-sponsor-segments.json) · Store page: https://www.sandbase.ai/model/particle/advertising-sponsor-segments
