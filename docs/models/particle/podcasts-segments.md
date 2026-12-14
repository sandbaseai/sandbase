# Particle Podcasts Segments API: pricing, parameters and code examples

`particle/podcasts-segments` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to pull one kind of section across a show: every interview, every ad read, every topic discussion in a date range.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-segments"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-segments', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-segments", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-segments", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-segments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Only this segment type.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `episode_id` | string |  | Only segments of one episode, by slug or id.  |
| `podcast_id` | string |  | Only segments from one show, by slug, id or Apple collection id.  |

## Details

Returns filtered structural audio segments across podcast episodes matching criteria such as show, episode, segment type, or date range. There is no global unconstrained feed, so at least one filter parameter is required in the request. Use this endpoint to track specific segment categories like ad reads, topic discussions, or intros across multiple episodes.

### Use cases

- Extract all sponsor ad reads across a podcast to track commercial placements.
- Retrieve all intro sections published by a show within a specific date window.
- Gather all topic discussion segments across episodes of a show for content aggregation.
- Audit specific pre-recorded or host-read ad spots across an entire show catalog.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-segments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"podcast_id": "1T88vwYCcGD71j6IkLI3SQ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `episode_id` | string | No | Only segments of one episode, by slug or id. |
| `podcast_id` | string | No | Only segments from one show, by slug, id or Apple collection id. |
| `type` | string | No | Only this segment type. |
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
      "audio_url": "https://cdn.particle.pro/podcast/episode/de9f9c51-7459-40f9-9bb9-dd2d33212f08/segment/audio/fb915160-4c5f-45ae-bf83-e31a7c8c72d0.mp3",
      "description": "The Daily introduces an episode about the U.S. lead in semiconductor technology and China’s efforts to catch up.",
      "duration_seconds": 54.945,
      "end_line": 10,
      "end_seconds": 71.647,
      "episode": {
        "id": "6m5Eo7znG9mGHSNgYxmEOG",
        "podcast": {
          "id": "1T88vwYCcGD71j6IkLI3SQ",
          "image_url": "https://image.simplecastcdn.com/images/7f2f4c05-9c2f-4deb-82b7-b538062bc22d/73549bf1-94b3-40ff-8aeb-b4054848ec1b/3000x3000/the-daily-album-art-original.jpg?a...",
          "popularity": 1,
          "slug": "the-daily",
          "title": "The Daily"
        },
        "published_at": "2026-12-14T10:45:00Z",
        "slug": "how-a-tiny-chip-became-americas-biggest-weapon",
        "title": "How a Tiny Chip Became America’s Biggest Weapon",
        "web_url": "https://radar.particle.pro/podcasts/the-daily/episodes/how-a-tiny-chip-became-americas-biggest-weapon"
      },
      "id": "7ehU2WgzpvvnqwFQnEB2Ya",
      "number": 2,
      "start_line": 5,
      "start_seconds": 16.701999999999998,
      "summary": "Natalie Kitroeff introduces The Daily.\nThe episode examines China’s access to advanced NVIDIA chips.\nPaul Mozur explains how America gained its technological...",
      "title": "America’s Chip Advantage",
      "type": "INTRO",
      "url": "https://radar.particle.pro/podcasts/the-daily/episodes/how-a-tiny-chip-became-americas-biggest-weapon?t=16.8"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional segments matching the filters are available. |
| `data[].id` | The unique identifier of the segment. |
| `data[].type` | The structural classification of the segment, such as INTRO, TOPIC_DISCUSSION, or AD. |
| `data[].start_seconds` | The starting offset of the segment within the episode audio, measured in seconds. |
| `data[].end_seconds` | The ending offset of the segment within the episode audio, measured in seconds. |
| `data[].duration_seconds` | The total duration of the segment, in seconds. |
| `data[].audio_url` | Direct URL to the isolated audio file for this specific segment. |
| `data[].summary` | A multi-line text summary detailing the contents of the segment. |
| `data[].episode.published_at` | The ISO 8601 UTC timestamp indicating when the parent episode was published. |

### Notes

- A filter such as `podcast_id`, `episode_id`, or `type` is required; requests cannot return an unfiltered global feed.
- Date filters `since` and `until` accept ISO 8601 date-time strings or bare dates (UTC days).
- Pagination uses opaque cursor tokens; pass the returned `cursor` alongside the original filter parameters on subsequent requests.
- To retrieve the entire structural breakdown of a single episode rather than querying across episodes, use [particle/podcasts-episode-segments](/apis/particle/podcasts-episode-segments).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-segments.json`](../../../catalog/models/particle/podcasts-segments.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-segments
