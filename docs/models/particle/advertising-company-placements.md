# Particle Advertising Company Placements API: pricing, parameters and code examples

`particle/advertising-company-placements` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for the feed of a company's actual ad reads, episode by episode, to read or audit them.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-placements", "id": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-placements', {'id': 'nvidia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-placements", {
  "id": "nvidia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-placements", sandbase.Params{
	"id": "nvidia",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-placements` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `podcast_id` | string |  | Only placements on one show.  |
| `sponsor_id` | string |  | Only placements attributed to this sponsor, keeping co-sponsors in the response.  |

## Details

This API retrieves a chronological feed of audio ad placements attributed to a specific company, ordered newest first. It requires a company identifier such as a slug, domain, or ID, with optional filters for sponsors, shows, and publication date ranges. Each placement entry includes segment audio links, exact timestamps, read types, and full episode and podcast metadata.

### Use cases

- Audit a competitor's podcast ad copy, frequency, and placement timing across shows.
- Verify proof of performance and placement type for your own brand's podcast ad buys.
- Extract audio clips and transcripts of host-read sponsorships for creative analysis.
- Track which podcast shows and episodes a brand sponsors within a specific date range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-placements" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `sponsor_id` | string | No | Only placements attributed to this sponsor, keeping co-sponsors in the response. |
| `podcast_id` | string | No | Only placements on one show. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "MTc5MzA5ODgwMDAwMDAwMDo5MDdjZDI1Ni1kYWY0LTQ5ZTEtOTE1Mi0zZDM2MzUyYTFlNDI",
  "data": [
    {
      "audio_url": "https://cdn.particle.pro/podcast/episode/0905ad0d-09cc-45c0-9c4b-cc496212e2cf/segment/audio/1e568922-977e-4ffe-a885-063b24c037c4.mp3",
      "description": "A promotional segment for Alex's Vibe Coding Academy, including live boot camps, courses, community access, and local AI training.",
      "duration_seconds": 57.235,
      "end_line": 937,
      "end_seconds": 3283.589,
      "episode": {
        "id": "H1WXbwzhEKO87AFGnsteZ",
        "podcast": {
          "id": "5VzXkUq9aZ41HP4PdflJL4",
          "image_url": "https://megaphone-images.spotifycdn.com/podcasts/52213fee-be4d-11f1-a69f-97c8857930c7/image/66f2fd5cd9300c45ca7394f621e04d3e.jpg?max-w=3000&max-h=3000&fit=cr...",
          "popularity": 0.2585429167198604,
          "slug": "alex-finn",
          "title": "Alex Finn"
        },
        "published_at": "2026-12-10T10:37:00Z",
        "slug": "live-anthropic-bans-openclaw-its-over",
        "title": "LIVE: Anthropic BANS OpenClaw. It's OVER!",
        "web_url": "https://radar.particle.pro/podcasts/alex-finn/episodes/live-anthropic-bans-openclaw-its-over"
      },
      "id": "vFJdV5jRc0liG7OWnnUPs",
      "number": 7,
      "placement_type": "MID_ROLL",
      "read_type": "HOST_READ",
      "sponsors": [
        {
          "company": {
            "description": "Nvidia is a leading developer of graphics processing units. Traditionally, GPUs were used to enhance the experience on computing platforms, most notably in g...",
            "domain": "nvidia.com",
            "id": "nvidia.com",
            "name": "Nvidia",
            "slug": "nvidia"
          },
          "id": "w6z9UiJAyNpTQZViwFIom",
          "name": "NVIDIA"
        }
      ],
      "start_line": 931,
      "start_seconds": 3226.354,
      "summary": "Promotion of an upcoming multi-agent and OpenClaw boot camp\nInvitation to join the Vibe Coding Academy\nCommunity membership and regularly updated video cours...",
      "title": "Vibe Coding Academy",
      "type": "AD",
      "url": "https://radar.particle.pro/podcasts/alex-finn/episodes/live-anthropic-bans-openclaw-its-over?t=3226.4"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination cursor to supply in subsequent requests to retrieve the next page of results. |
| `has_more` | A boolean indicating whether additional pages of placement results are available. |
| `data[].audio_url` | Direct URL to the audio file snippet for the identified advertising placement. |
| `data[].placement_type` | The position of the ad segment within the episode, such as PRE_ROLL, MID_ROLL, or POST_ROLL. |
| `data[].read_type` | The delivery style of the advertisement, such as HOST_READ. |
| `data[].duration_seconds` | The total duration of the ad placement segment in decimal seconds. |
| `data[].start_seconds` | The offset time in decimal seconds from the beginning of the episode where the ad read starts. |
| `data[].episode.title` | The title of the podcast episode containing the placement. |
| `data[].episode.published_at` | The publication timestamp of the episode in ISO 8601 UTC format. |
| `data[].sponsors[].company.domain` | The primary web domain identifying the sponsoring company. |

### Notes

- The `id` parameter accepts a company slug, domain name, or internal identifier.
- Date filtering via `since` and `until` supports ISO 8601 timestamps or bare dates that cover the entire UTC day.
- Pagination uses the opaque `cursor` string; when requesting subsequent pages, retain the original query filters alongside the cursor.
- To inspect broader advertising activity across podcasts, see [particle/advertising-company-shows](/apis/particle/advertising-company-shows) or [particle/advertising-company-overview](/apis/particle/advertising-company-overview).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-placements.json`](../../../catalog/models/particle/advertising-company-placements.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-placements
