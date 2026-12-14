# Particle Podcasts Show Episodes API: pricing, parameters and code examples

`particle/podcasts-show-episodes` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to get from a show to its episodes and their ids: the latest episode, an episode by title, or the run of episodes in a date range.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-episodes", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-episodes', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-episodes", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-episodes", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-episodes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string |  | Only episodes whose title contains this text, case-insensitively. Titles only; to search what was said use podcasts/episodes/search with podcast_id.  |
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `published_after` | string |  | Only episodes published after this ISO 8601 date or date-time.  |
| `published_before` | string |  | Only episodes published before this ISO 8601 date or date-time.  |

## Details

This API returns full episode records for a specified podcast, ordered chronologically with the newest episodes first. It requires a show identifier (a Particle ID, a validated podcast slug, or an Apple collection ID) and supports optional filtering by episode title, publication dates, and pagination limits.

### Use cases

- Retrieve the most recent episode and its audio stream URL for a given podcast.
- Resolve a podcast show slug or ID into specific episode IDs for transcript or segment queries.
- Filter a show's archive to find episodes published within a specific date range.
- Find a specific episode by searching for keywords within its title.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-episodes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `q` | string | No | Only episodes whose title contains this text, case-insensitively. Titles only; to search what was said use podcasts/episodes/search with podcast_id. |
| `published_after` | string | No | Only episodes published after this ISO 8601 date or date-time. |
| `published_before` | string | No | Only episodes published before this ISO 8601 date or date-time. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "audio_url": "https://cdn.particle.pro/url/media/de9f9c51-7459-40f9-9bb9-dd2d33212f08/07ede98d8cc69bbaff7c88cc360cf93cbfce4f942537db7790aa16b80c057544",
      "clip_count": 12,
      "description": "At the heart of the scandals swirling around Jensen Huang, the chief executive of Nvidia, is a policy fight over whether China should have access to America’...",
      "duration_seconds": 2214.452244895,
      "entity_count": 55,
      "explicit": false,
      "has_transcript": true,
      "id": "6m5Eo7znG9mGHSNgYxmEOG",
      "image_url": "https://cdn.particle.pro/url/media/de9f9c51-7459-40f9-9bb9-dd2d33212f08/3a3bea250f6e2d893a1d4bc84b5d2cc204c28f029a6c84c1c21a97df6666268e",
      "language": "en",
      "podcast": {
        "id": "1T88vwYCcGD71j6IkLI3SQ",
        "image_url": "https://cdn.particle.pro/url/media/304b84f0-07b0-5265-b6b7-da5cf5aeb56e/379b8d1e88f8ce672addc53d842e9bb358aa77187c9613ef47e58803e738d14c",
        "slug": "the-daily",
        "title": "The Daily"
      },
      "published_at": "2026-12-14T10:45:00Z",
      "segment_count": 17,
      "slug": "how-a-tiny-chip-became-americas-biggest-weapon",
      "speakers": [
        {
          "entity": {
            "description": "Journalist",
            "id": "1GmOP1C2ptOmpAztoU",
            "image_url": "https://static01.nyt.com/images/2019/03/01/multimedia/author-natalie-kitroeff/author-natalie-kitroeff-superJumbo.png",
            "name": "Natalie Kitroeff",
            "person": {
              "company": "The New York Times Company",
              "id": "7JHw484rGF9C5HgyhZb1uc"
            },
            "slug": "natalie-kitroeff",
            "type": {
              "name": "Person",
              "slug": "person"
            }
          },
          "name": "Natalie Kitroeff",
          "person": {
            "description": "Journalist and co-host of The New York Times' podcast The Daily, formerly the Times' Mexico City bureau chief.",
            "id": "7JHw484rGF9C5HgyhZb1uc",
            "name": "Natalie Kitroeff",
            "slug": "natalie-kitroeff"
          },
          "role": "HOST",
          "speaking_duration_seconds": 535.265999961
        }
      ],
      "title": "How a Tiny Chip Became America’s Biggest Weapon",
      "topics": [
        {
          "ancestry_path": "l7WlH",
          "id": "4KDS8NM",
          "name": "Geopolitics",
          "slug": "geopolitics"
        }
      ],
      "transcript_status": "transcribed",
      "url": "https://dts.podtrac.com/redirect.mp3/pdst.fm/e/pfx.vpixl.com/6qj4J/pscrb.fm/rss/p/tracking.swap.fm/track/4jdbJYYRKqK96EGqOzQb/nyt.simplecastaudio.com/03d8b49..."
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination cursor string to pass into subsequent requests to retrieve the next page of episodes. |
| `data[].id` | Unique Particle identifier for the episode. |
| `data[].title` | Title of the episode. |
| `data[].duration_seconds` | Total duration of the audio file in seconds. |
| `data[].published_at` | Publication date and time of the episode formatted as an ISO 8601 string. |
| `data[].audio_url` | Direct URL pointing to the hosted audio file. |
| `data[].has_transcript` | Boolean flag indicating whether a text transcript is available for the episode. |
| `data[].speakers[].name` | Full name of an identified speaker participating in the episode. |
| `data[].speakers[].role` | Assigned role of the speaker in the episode, such as HOST or GUEST. |
| `data[].topics[].name` | Categorical subject or topic tag assigned to the episode. |

### Notes

- The id parameter accepts a podcast slug, Particle ID, or Apple collection ID, but custom or guessed slugs return 404 errors; only use slugs obtained directly from API responses.
- The q parameter only performs case-insensitive filtering on episode titles. To search spoken transcript content across an episode, use [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search).
- Pagination is handled via the cursor field; repeat the original query filters while supplying the returned cursor to fetch subsequent pages.
- Date filters (published_after and published_before) require valid ISO 8601 date or date-time strings.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-episodes.json`](../../../catalog/models/particle/podcasts-show-episodes.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-episodes
