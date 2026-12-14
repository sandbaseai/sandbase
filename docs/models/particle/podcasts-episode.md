# Particle Podcasts Episode API: pricing, parameters and code examples

`particle/podcasts-episode` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use episode.id from a search match to get the full record and, when available, its web URL or direct audio stream.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode", {
  "id": "3YghED6frj1YbGrSP9GfGl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode", sandbase.Params{
	"id": "3YghED6frj1YbGrSP9GfGl",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |

## Details

This endpoint returns complete metadata for a single podcast episode, including duration, topic tags, speaker metrics, and parent show details. It requires a single episode identifier or slug.

### Use cases

- Populate an episode detail page with full show context, runtime, and speaker statistics.
- Retrieve direct CDN audio URLs to power media playback in an audio player.
- Check transcript readiness before fetching dialogue text.
- Index episode topic tags and taxonomy paths for content discovery systems.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "audio_url": "https://cdn.particle.pro/url/media/74f42c41-6c72-45dd-927e-600534239723/ea12c42ef54a9e6af828d9b3d9a974f68955cee7527c938681f0cf1cfb7e8e04",
  "description": "James gives full credit to Havertz, Tzolis, Bruno Guimaraes & Martin Odegaard after they all played a big part in Arsenal's win having had weeks of criticism...",
  "duration_seconds": 1211.924897958,
  "entity_count": 39,
  "explicit": false,
  "external_links": [
    {
      "identifier": "d91e3db2-f714-11f1-aba2-378b5ed7aa7f",
      "platform": {
        "display_name": "RSS guid",
        "name": "guid",
        "type": "other"
      }
    }
  ],
  "has_transcript": true,
  "id": "3YghED6frj1YbGrSP9GfGl",
  "language": "en",
  "podcast": {
    "best_rank": {
      "captured_at": "2026-12-13T23:10:00.572885Z",
      "category_slug": "sports-news",
      "chart_type": "top_podcasts",
      "country": "bw",
      "rank": 1,
      "source": "apple"
    },
    "id": "1y1TfWipIGOfQlcxhBihDl",
    "image_url": "https://cdn.particle.pro/url/media/40aa9c83-535b-4241-88c3-5c4036ab75b1/fde0fb4021715dd4f5a64d4e7b7efdeaa339dd8feccc9014b31bc28c09878918",
    "popularity": 0.8838886761138772,
    "publisher": {
      "id": "1VVrkxpCzGRXvna7ODmN8S",
      "name": "JAB Media",
      "slug": "jab-media"
    },
    "slug": "the-goonerverse",
    "suitability_tier": "SAFE",
    "title": "The Goonerverse Podcast"
  },
  "published_at": "2026-12-13T16:47:00Z",
  "segment_count": 11,
  "slug": "give-them-credit-arsenal-4-1-bournemouth",
  "speakers": [
    {
      "name": "James",
      "role": "HOST",
      "speaking_duration_seconds": 848.566999856
    }
  ],
  "title": "Give Them Credit! | Arsenal 4-1 Bournemouth",
  "topics": [
    {
      "ancestry": "Media > Sports media",
      "ancestry_path": "cbYxV4FmcYzPX5s",
      "id": "1A0EgxKI8gZ2PM",
      "name": "Football commentary",
      "slug": "media/sports-media/football-commentary"
    }
  ],
  "transcript_status": "transcribed",
  "url": "https://traffic.megaphone.fm/COMG3672967674.mp3"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Unique alphanumeric identifier for the episode. |
| `title` | Title of the episode. |
| `duration_seconds` | Total duration of the audio in seconds as a floating-point number. |
| `published_at` | Publication date and time formatted as an ISO 8601 UTC timestamp. |
| `audio_url` | Direct URL to the hosted audio file, or null if unavailable. |
| `podcast.id` | Identifier for the podcast show that published this episode. |
| `speakers[].speaking_duration_seconds` | Total time in seconds that the individual speaker spoke during the episode. |
| `topics[].ancestry` | Hierarchical category chain for the assigned topic, separated by '>'. |
| `transcript_status` | Current processing state of the transcript, such as 'transcribed'. |

### Notes

- The id parameter requires an episode identifier or slug; podcast show slugs are not accepted.
- Neither audio_url nor external media URLs are guaranteed to be present for every episode.
- To retrieve the actual spoken text and timestamps for an episode, call [particle/podcasts-transcript](/apis/particle/podcasts-transcript).
- Episode IDs can be obtained from search results using [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode.json`](../../../catalog/models/particle/podcasts-episode.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode
