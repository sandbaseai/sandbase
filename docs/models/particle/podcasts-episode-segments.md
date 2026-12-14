# Particle Podcasts Episode Segments API: pricing, parameters and code examples

`particle/podcasts-episode-segments` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to see the structure of an episode and pick the section to read: which time ranges are ads to skip, where the interview starts, what each discussion covers.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-segments", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-segments', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-segments", {
  "id": "3YghED6frj1YbGrSP9GfGl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-segments", sandbase.Params{
	"id": "3YghED6frj1YbGrSP9GfGl",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-segments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return. Omit for all of them.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API retrieves an ordered sequence of AI-identified segments for a specified podcast episode, including intros, ad reads, interviews, and topic discussions. Requests require an episode ID or slug, with optional parameters to limit results or paginate through long sequences. Each segment provides precise timestamps, transcripts offsets, and audio URLs.

### Use cases

- Detect and skip advertisement segments using precise start and end timestamps.
- Generate interactive chapter markers and episode navigation menus for podcast players.
- Identify exact time intervals where specific topics or interviews begin.
- Fetch segment-specific audio clips directly via dedicated media URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-segments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `limit` | number | No | Maximum records to return. Omit for all of them. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "audio_url": "https://cdn.particle.pro/podcast/episode/74f42c41-6c72-45dd-927e-600534239723/segment/audio/ac3d7a4c-1fb5-40d1-a7ca-d4ef3604b6e0.mp3",
      "description": "Kalshi promotes prediction-market trading for soccer outcomes.",
      "duration_seconds": 37.91,
      "end_line": 10,
      "end_seconds": 38.001,
      "episode": {
        "id": "3YghED6frj1YbGrSP9GfGl",
        "podcast": {
          "id": "1y1TfWipIGOfQlcxhBihDl",
          "image_url": "https://d3t3ozftmdmh3i.cloudfront.net/staging/podcast_uploaded_nologo/41537142/41537142-1733839651218-b3b3fbc2960ba.jpg",
          "popularity": 0.8838886761138772,
          "slug": "the-goonerverse",
          "title": "The Goonerverse Podcast"
        },
        "published_at": "2026-12-13T16:47:00Z",
        "slug": "give-them-credit-arsenal-4-1-bournemouth",
        "title": "Give Them Credit! | Arsenal 4-1 Bournemouth",
        "web_url": "https://radar.particle.pro/podcasts/the-goonerverse/episodes/give-them-credit-arsenal-4-1-bournemouth"
      },
      "id": "5F0m5Yl7vJq3sOKr2ohYAa",
      "number": 1,
      "read_type": "PRE_RECORDED",
      "start_line": 1,
      "start_seconds": 0.091,
      "summary": "Listeners can trade on league, European qualification, and trophy predictions.\nThe ad explains that users trade against peers rather than a house.\nA CUP26 pr...",
      "title": "Kalshi Soccer Predictions",
      "type": "AD",
      "url": "https://radar.particle.pro/podcasts/the-goonerverse/episodes/give-them-credit-arsenal-4-1-bournemouth?t=0.1"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | The unique identifier string for the segment. |
| `data[].number` | The sequential 1-based index representing the order of the segment within the episode. |
| `data[].type` | The classification category of the segment, such as AD. |
| `data[].start_seconds` | The playback start offset from the beginning of the episode, expressed in seconds as a float. |
| `data[].end_seconds` | The playback end offset from the beginning of the episode, expressed in seconds as a float. |
| `data[].duration_seconds` | The total length of the segment, expressed in seconds as a float. |
| `data[].start_line` | The starting transcript line index corresponding to this segment. |
| `data[].end_line` | The ending transcript line index corresponding to this segment. |
| `data[].audio_url` | Direct HTTPS URL to stream or download the audio file for this specific segment. |
| `has_more` | Boolean flag indicating whether additional segment records remain on subsequent pages. |

### Notes

- Provide an episode ID or slug in `id`; podcast show slugs are not accepted.
- Omit `limit` to retrieve all segments at once, or use it alongside `cursor` to paginate through results.
- To retrieve the spoken text for any returned segment, use [particle/podcasts-segment-transcript](/apis/particle/podcasts-segment-transcript).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-segments.json`](../../../catalog/models/particle/podcasts-episode-segments.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-segments
