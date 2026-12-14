# Particle Advertising Company Shows API: pricing, parameters and code examples

`particle/advertising-company-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for where a company advertises, ranked by volume, with the reads to sample.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-shows", "id": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-shows', {'id': 'nvidia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-shows", {
  "id": "nvidia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-shows", sandbase.Params{
	"id": "nvidia",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Rows per page. This endpoint caps at 24.  |
| `since` | string |  | Only episodes published on or after this ISO 8601 date or date-time.  |
| `until` | string |  | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `podcast_id` | string |  | Only one show.  |
| `sponsor_id` | string |  | Narrow rows to this sponsor identity while keeping the company constraint.  |
| `publisher_id` | string |  | Only one publisher's shows.  |
| `preview_limit` | number |  | Previews per show when previews are included.  |
| `include_facets` | boolean |  | Include exhaustive show and network filter metadata; honoured only without a cursor.  |
| `include_previews` | string |  | Include recent ad segment previews per show.  |
| `include_sponsors` | string |  | Include company-wide sponsor totals.  |

## Details

This API returns podcast shows ranked by the volume of ads run by a specific company, alongside sponsor breakdowns and recent ad segment previews. It requires a company identifier such as a slug, domain, or ID, with optional filters for date ranges, publishers, and specific sponsors.

### Use cases

- Identify which podcast shows receive the highest ad placement volume from a target company.
- Sample recent ad audio recordings and transcripts run by a brand on specific podcasts.
- Analyze whether a company advertises under multiple sponsor identities across different shows.
- Filter a brand's podcast ad appearances within a defined historical date window.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `sponsor_id` | string | No | Narrow rows to this sponsor identity while keeping the company constraint. |
| `podcast_id` | string | No | Only one show. |
| `publisher_id` | string | No | Only one publisher's shows. |
| `include_facets` | boolean | No | Include exhaustive show and network filter metadata; honoured only without a cursor. |
| `include_sponsors` | string | No | Include company-wide sponsor totals. |
| `include_previews` | string | No | Include recent ad segment previews per show. |
| `preview_limit` | number | No | Previews per show when previews are included. |
| `since` | string | No | Only episodes published on or after this ISO 8601 date or date-time. |
| `until` | string | No | Only episodes published before this ISO 8601 date or date-time. A bare date covers that whole UTC day. |
| `limit` | number | No | Rows per page. This endpoint caps at 24. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCS",
  "data": [
    {
      "ad_count": 10,
      "episode_count": 8,
      "last_seen_at": "2026-01-06T21:08:05Z",
      "podcast": {
        "id": "6twU9iLFrOwDDVKva4RGmr",
        "image_url": "https://cdn.particle.pro/url/media/e2c9cb7a-9808-5d4e-a87c-084f1688b53d/33674b2fbde8da28512a3adb927ddc3a9d6bb9c74db1690e166be7470d743050",
        "popularity": 0.9609132303502277,
        "publisher": {
          "id": "6h1n4xhLKOZO9lVerQqgXw",
          "name": "Giant Bomb",
          "slug": "giant-bomb"
        },
        "slug": "giant-bombcast",
        "title": "Giant Bombcast"
      },
      "preview_segments": [
        {
          "segment": {
            "audio_url": "https://cdn.particle.pro/podcast/episode/a6b88aa2-bda1-457b-8310-09346ccc14bc/segment/audio/5e2365c7-c05d-4f0b-a04e-d30a6942f7b0.mp3",
            "description": "Produced sketch ad featuring Jan and Grubb demonstrating NVIDIA Broadcast AI features on MAINGEAR studio PCs.",
            "duration_seconds": 114.359,
            "end_line": 1999,
            "end_seconds": 3925.625,
            "episode": {
              "id": "54b3qKms9iUMDJUDJjNOxQ",
              "podcast": {
                "id": "6twU9iLFrOwDDVKva4RGmr",
                "image_url": "https://d3wo5wojvuv7l.cloudfront.net/t_rss_itunes_square_1400/images.spreaker.com/original/b4613136cd7133281185425b67f068ad.jpg",
                "popularity": 0.9609132303502277,
                "slug": "giant-bombcast",
                "title": "Giant Bombcast"
              },
              "published_at": "2026-01-06T21:08:05Z",
              "slug": "922-big-rug-fomo",
              "title": "922: Big Rug FOMO",
              "web_url": "https://radar.particle.pro/podcasts/giant-bombcast/episodes/922-big-rug-fomo"
            },
            "id": "2rdSEqbPQDATrXaESu48Tg",
            "number": 7,
            "read_type": "HOST_READ",
            "start_line": 1970,
            "start_seconds": 3811.266,
            "summary": "Comedy bit about turning Grubb’s cave into a pro studio\nShowcases audio noise removal, auto-framing & eye-contact\nMentions NVIDIA Studio drivers and MAINGEAR...",
            "title": "NVIDIA Broadcast / MAINGEAR Spot",
            "type": "AD",
            "url": "https://radar.particle.pro/podcasts/giant-bombcast/episodes/922-big-rug-fomo?t=3811.3"
          },
          "sponsors": [
            {
              "company": {
                "description": "Nvidia is a leading developer of graphics processing units. Traditionally, GPUs were used to enhance the experience on computing platforms, most notably in gaming applications on PCs. GPU use cases have since emerged as important semiconductors used in artificial intelligence to run large language models. Nvidia not only offers AI GPUs, but also a software platform, Cuda, used for AI model development and training. Nvidia is also expanding its data center networking solutions, helping to tie GPUs together to handle complex workloads.",
                "domain": "nvidia.com",
                "id": "nvidia.com",
                "name": "Nvidia",
                "slug": "nvidia"
              },
              "id": "w6z9UiJAyNpTQZViwFIom",
              "name": "NVIDIA"
            }
          ]
        }
      ],
      "sponsors": [
        {
          "ad_count": 10,
          "episode_count": 8,
          "last_seen_at": "2026-01-06T21:08:05Z",
          "sponsor": {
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
        }
      ]
    }
  ],
  "has_more": true,
  "sponsors": [
    {
      "ad_count": 107,
      "episode_count": 90,
      "last_seen_at": "2026-12-10T10:37:00Z",
      "sponsor": {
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
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination token to pass into subsequent requests to retrieve the next page of results. |
| `data[].ad_count` | The total number of ad segments detected for the company on the specified podcast show. |
| `data[].episode_count` | The number of distinct episodes of the show that contain ads from the company. |
| `data[].last_seen_at` | The ISO 8601 UTC timestamp of the most recent episode where the company's ad appeared. |
| `data[].podcast.id` | The unique identifier string for the podcast show. |
| `data[].podcast.title` | The display title of the podcast show. |
| `data[].preview_segments[].segment.audio_url` | Direct URL to the audio file containing the extracted ad segment. |
| `data[].preview_segments[].segment.duration_seconds` | The length of the ad segment measured in seconds. |
| `data[].preview_segments[].segment.read_type` | The ad execution format, such as HOST_READ. |
| `data[].sponsors[].sponsor.name` | The display name of the sponsor entity associated with the ad placements on the show. |

### Notes

- Results are paginated up to a maximum limit of 24 shows per page using an opaque cursor string.
- Dates passed to `since` and `until` must follow ISO 8601 format; bare date strings are evaluated across the full UTC day.
- The `include_facets` parameter returns exhaustive filter metadata only on the initial request when no `cursor` is provided.
- For broader brand-level campaign metrics, explore [particle/advertising-company-overview](/apis/particle/advertising-company-overview) or inspect specific placements via [particle/advertising-company-placements](/apis/particle/advertising-company-placements).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-shows.json`](../../../catalog/models/particle/advertising-company-shows.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-shows
