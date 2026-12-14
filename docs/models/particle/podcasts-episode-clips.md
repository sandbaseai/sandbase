# Particle Podcasts Episode Clips API: pricing, parameters and code examples

`particle/podcasts-episode-clips` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for the quotable moments of an episode as bounded, playable ranges with a kind and a speaker.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-clips", "id": "4Cd1NWbbc4EJAiH7ZFNtsN"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-clips', {'id': '4Cd1NWbbc4EJAiH7ZFNtsN'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-clips", {
  "id": "4Cd1NWbbc4EJAiH7ZFNtsN"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-clips", sandbase.Params{
	"id": "4Cd1NWbbc4EJAiH7ZFNtsN",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-clips` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This endpoint returns highlight audio clips and quote snippets from a specific podcast episode, ranked from highest to lowest engagement score. It requires a valid episode identifier or episode slug. Each clip record includes start and end timestamps, audio stream URLs, contextual metadata, and speaker details.

### Use cases

- Displaying playable audio highlights and top quotes on an episode details page.
- Creating short-form audio previews and soundbites for social media sharing.
- Directing listeners to high-impact moments within long podcast recordings using precise timestamps.
- Filtering an episode's key moments by clip category such as emotional, shocking, or controversial.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-clips" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "4Cd1NWbbc4EJAiH7ZFNtsN"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "audio_url": "https://cdn.particle.pro/podcast/episode/8a1ecfdf-7914-49b0-8ce8-289f2a83791f/clip/audio/ffb499f0-ee57-4be8-a4b1-79b44b84bfc3.mp3",
      "description": "Detective Jones tells Anderson that the man she shot has died. Her repeated apologies capture the immediate shock and horror of learning the shooting was fatal.",
      "duration_seconds": 20.236,
      "end_seconds": 3617.189,
      "engagement_score": 100,
      "episode": {
        "id": "4Cd1NWbbc4EJAiH7ZFNtsN",
        "podcast": {
          "id": "8XlAFP67yP3C43PCypkQG",
          "image_url": "https://d3wo5wojvuv7l.cloudfront.net/t_rss_itunes_square_1400/images.spreaker.com/original/b4eb010137318674c5776990719c9bcd.jpg",
          "popularity": 0.5595557257755649,
          "slug": "true-crime-podcast-2026",
          "title": "True Crime Podcast 2026 - Police Interrogations, 911 Calls and True Police Stories Podcast"
        },
        "published_at": "2026-10-23T10:00:03Z",
        "slug": "she-didnt-know-the-murder-was-caught-on-cctv",
        "title": "She didn't know the murder was caught on CCTV",
        "web_url": "https://radar.particle.pro/podcasts/true-crime-podcast-2026/episodes/she-didnt-know-the-murder-was-caught-on-cctv"
      },
      "id": "7mVZrRywf7AO0dg4t2Kc6N",
      "intro_statement": "Then detectives revealed the victim had died.",
      "quote": "I'm sorry.",
      "segment": {
        "id": "2YvmDp7CDHRt2GaVZtHBbz",
        "title": "Evidence, Intent, and Arrest",
        "type": "INTERVIEW"
      },
      "speaker": {
        "name": "speaker_1",
        "role": "SOUNDBITE_SPEAKER"
      },
      "start_seconds": 3596.953,
      "title": "She Learns He Died",
      "type": "EMOTIONAL",
      "url": "https://radar.particle.pro/podcasts/true-crime-podcast-2026/episodes/she-didnt-know-the-murder-was-caught-on-cctv?t=3597"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique alphanumeric identifier for the individual highlight clip. |
| `data[].audio_url` | Direct URL to stream or download the MP3 audio file for the extracted clip. |
| `data[].start_seconds` | The start time of the clip within the full episode audio, measured in seconds. |
| `data[].end_seconds` | The end time of the clip within the full episode audio, measured in seconds. |
| `data[].engagement_score` | An integer engagement rating used to sort clips in descending order. |
| `data[].quote` | The transcribed speech or soundbite spoken during the clip window. |
| `data[].type` | The classification label for the clip tone or content style, such as EMOTIONAL, SHOCKING, or CONTROVERSIAL. |
| `data[].speaker.name` | The display name of the identified speaker within the clip. |
| `data[].segment.id` | The identifier of the parent segment within the episode that contains this clip. |
| `has_more` | Boolean indicator showing whether additional pages of clips are available for this episode. |

### Notes

- Pass an episode ID or slug in the `id` field, which can be retrieved from [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search); show slugs will not work.
- Supports cursor-based pagination using the opaque `cursor` parameter alongside the optional `limit` argument.
- To read the full text transcript of a specific clip, query [particle/podcasts-clip-transcript](/apis/particle/podcasts-clip-transcript) with the clip ID.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-clips.json`](../../../catalog/models/particle/podcasts-episode-clips.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-clips
