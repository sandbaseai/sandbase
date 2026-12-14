# Particle Podcasts Clips API: pricing, parameters and code examples

`particle/podcasts-clips` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use to browse quotable moments by show, speaker or kind.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-clips"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-clips', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-clips", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-clips", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-clips` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Clip kind: SPICY, CONTROVERSIAL, EMOTIONAL, FUNNY, SHOCKING, INSIGHTFUL, INFORMATIVE, EDUCATIONAL, PHILOSOPHICAL, AHA_MOMENT, NOTABLE_LINE, BEST_STORY or DEBATE_DISAGREEMENT.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `speaker` | string |  | Only clips whose primary speaker is this person, by person slug, entity slug or id.  |
| `episode_id` | string |  | Only clips from one episode.  |
| `podcast_id` | string |  | Only clips from one show.  |
| `min_engagement` | number |  | Minimum engagement potential, 0 to 100; above 70 is a strong clip.  |

## Details

Returns curated highlight clips from podcast episodes, ranked by engagement potential and categorized by conversational tone. It accepts optional filters for specific episodes, shows, speakers, clip types, and minimum engagement thresholds. For subject-based keyword queries across episodes, use search endpoints where relevant clips are attached directly to matching episode records.

### Use cases

- Populate a short-form audio feed featuring funny, spicy, or shocking quotes across top-ranking podcasts.
- Retrieve high-engagement audio highlights featuring a specific guest speaker using their identifier or slug.
- Display embeddable soundbites with direct audio URLs and timestamps for an episode details page.
- Filter for educational or insightful highlights from a single show to generate automated weekly recaps.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-clips" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `episode_id` | string | No | Only clips from one episode. |
| `podcast_id` | string | No | Only clips from one show. |
| `speaker` | string | No | Only clips whose primary speaker is this person, by person slug, entity slug or id. |
| `type` | string | No | Clip kind: SPICY, CONTROVERSIAL, EMOTIONAL, FUNNY, SHOCKING, INSIGHTFUL, INFORMATIVE, EDUCATIONAL, PHILOSOPHICAL, AHA_MOMENT, NOTABLE_LINE, BEST_STORY or DEBATE_DISAGREEMENT. |
| `min_engagement` | number | No | Minimum engagement potential, 0 to 100; above 70 is a strong clip. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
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
          "popularity": 0.48137083351116045,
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
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique alphanumeric identifier for the podcast clip. |
| `data[].title` | Descriptive title summarizing the action or quote in the clip. |
| `data[].audio_url` | Direct URL to the clip's extracted audio file in MP3 or M4A format. |
| `data[].duration_seconds` | Total duration of the audio clip measured in seconds. |
| `data[].start_seconds` | Offset in seconds marking where the clip begins within the full episode audio. |
| `data[].engagement_score` | Relative virality and engagement potential score ranging from 0 to 100. |
| `data[].type` | Classification tag defining the emotional or rhetorical nature of the clip, such as EMOTIONAL or SHOCKING. |
| `data[].speaker.name` | Name of the primary person speaking in the highlight clip. |
| `data[].episode.id` | Unique identifier of the episode from which the clip was extracted. |
| `cursor` | Opaque pagination cursor string used to fetch the next set of results. |

### Notes

- Pagination uses opaque cursor strings via the `cursor` parameter; all other original filter parameters must be preserved across requests.
- The `min_engagement` filter accepts numbers between 0 and 100, where scores above 70 indicate high-performing clips.
- The `type` parameter accepts exact enum values such as SPICY, CONTROVERSIAL, EMOTIONAL, FUNNY, SHOCKING, INSIGHTFUL, INFORMATIVE, EDUCATIONAL, PHILOSOPHICAL, AHA_MOMENT, NOTABLE_LINE, BEST_STORY, or DEBATE_DISAGREEMENT.
- To access full speech text for an individual snippet, pass its identifier to [particle/podcasts-clip-transcript](/apis/particle/podcasts-clip-transcript), or use [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) to find clips matched to specific topics.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-clips.json`](../../../catalog/models/particle/podcasts-clips.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-clips
