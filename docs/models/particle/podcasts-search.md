# Particle Podcasts Search API: pricing, parameters and code examples

`particle/podcasts-search` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to turn a show name into its slug and record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-search", "q": "basketball"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-search', {'q': 'basketball'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-search", {
  "q": "basketball"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-search", sandbase.Params{
	"q": "basketball",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `q` | string | yes | Show name, forgiving of typos, missing words and qualifiers (offline jon favreau, equity techcrunch).  |
| `sort` | string |  | relevance ranks by match quality (the default with q); popularity orders by global popularity percentile.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `has_ads` | string |  | true for shows with detected advertising, false for ad-free shows with enough analysed episodes to say so.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `topic_id` | string |  | Restrict to a topic, by topic id or ancestry slug such as technology/artificial-intelligence. Matches shows where the topic is at least a fifth of their episodes.  |
| `has_video` | string |  | Whether episodes have discovered video versions.  |
| `format_signal` | string |  | Detected production formats, comma-separated to match any: interview, panel, call_in, solo_narrated.  |
| `guest_frequency` | string |  | How often episodes feature a guest, comma-separated to match any: for example regular,always for interview shows, never for shows without guests.  |
| `suitability_tier` | string |  | Only shows whose latest brand-suitability assessment is this IAB Tech Lab tier. Shows never assessed are excluded when set.  |
| `publishing_status` | string |  | active has released an episode in the last 90 days; dormant has not.  |
| `popularity_threshold` | number |  | Only shows at or above this global popularity percentile, in (0, 1].  |
| `max_episodes_per_week` | number |  | Only shows publishing at most this many episodes a week.  |
| `min_episodes_per_week` | number |  | Only shows publishing at least this many episodes a week over the trailing 90 days.  |
| `max_avg_episode_minutes` | number |  | Only shows whose average episode runs at most this many minutes.  |
| `min_avg_episode_minutes` | number |  | Only shows whose average episode runs at least this many minutes.  |

## Details

The Particle Podcasts Search endpoint searches podcast shows by title and metadata using fuzzy matching that accounts for typos and missing words. It accepts a search query along with optional metadata filters such as topic, language, brand suitability, and publishing frequency. Each result includes the show's identifiers, format metrics, recurring speakers, and a match quality score.

### Use cases

- Resolve imprecise podcast titles into canonical show IDs and slugs for downstream lookups.
- Filter podcast search results by production traits such as guest frequency, video availability, or episode length.
- Identify active, brand-safe podcasts within a specific topic or language category.
- Screen shows that meet a minimum global popularity percentile threshold.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"q": "basketball"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `q` | string | Yes | Show name, forgiving of typos, missing words and qualifiers (offline jon favreau, equity techcrunch). |
| `topic_id` | string | No | Restrict to a topic, by topic id or ancestry slug such as technology/artificial-intelligence. Matches shows where the topic is at least a fifth of their episodes. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `sort` | string | No | relevance ranks by match quality (the default with q); popularity orders by global popularity percentile. |
| `suitability_tier` | string | No | Only shows whose latest brand-suitability assessment is this IAB Tech Lab tier. Shows never assessed are excluded when set. |
| `popularity_threshold` | number | No | Only shows at or above this global popularity percentile, in (0, 1]. |
| `guest_frequency` | string | No | How often episodes feature a guest, comma-separated to match any: for example regular,always for interview shows, never for shows without guests. |
| `format_signal` | string | No | Detected production formats, comma-separated to match any: interview, panel, call_in, solo_narrated. |
| `has_ads` | string | No | true for shows with detected advertising, false for ad-free shows with enough analysed episodes to say so. |
| `has_video` | string | No | Whether episodes have discovered video versions. |
| `min_avg_episode_minutes` | number | No | Only shows whose average episode runs at least this many minutes. |
| `max_avg_episode_minutes` | number | No | Only shows whose average episode runs at most this many minutes. |
| `min_episodes_per_week` | number | No | Only shows publishing at least this many episodes a week over the trailing 90 days. |
| `max_episodes_per_week` | number | No | Only shows publishing at most this many episodes a week. |
| `publishing_status` | string | No | active has released an episode in the last 90 days; dormant has not. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "description": "Locked On Fantasy Basketball podcast is your daily ticket to stay ahead of the game and the first to know the latest news, analysis, and insider info for all...",
      "episode_count": 522,
      "explicit": false,
      "format": {
        "avg_episode_minutes": 36,
        "episodes_per_week": 14.86,
        "guest_frequency": "rare",
        "has_ads": true,
        "has_video": true,
        "publishing_status": "active",
        "signals": [
          "solo_narrated"
        ]
      },
      "id": "4nVaR2Gse7FykKN6QEkZGD",
      "image_url": "https://cdn.particle.pro/url/media/9daa3935-1da3-52b5-ad6b-a7e5881475a9/ef297e0fb05d71f0d1aaa4bc9f5724658482ea51aeffe96ad67ea280f544e32f",
      "language": "en-us",
      "match_quality": "partial",
      "popularity": 0.975566557125176,
      "slug": "locked-on-fantasy-basketball",
      "speakers": [
        {
          "entity": {
            "id": "1GmOP1C2ptNmEFp6kT",
            "image_url": "https://mixwiththemasters.com/media/cache/resolve/meta_image/masters/2024-03-josh-lloyd-watson-inside-image-01-3d8e29593743ed7791f22d40382cc494911512e4.png",
            "name": "Josh Lloyd",
            "slug": "josh-lloyd"
          },
          "name": "Josh Lloyd",
          "occurrences": 522,
          "role": "HOST"
        }
      ],
      "suitability_tier": "SAFE",
      "title": "Locked On Fantasy Basketball – Daily NBA Fantasy Basketball Podcast",
      "url": "https://feeds.simplecast.com/vaGXFJKO"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | Unique alphanumeric identifier for the podcast show. |
| `data[].slug` | URL-safe string slug derived from the show title. |
| `data[].match_quality` | Confidence rating for how well the show matches the search query, ranging from speculative to exact. |
| `data[].popularity` | Global popularity percentile rank for the show, expressed as a float between 0 and 1. |
| `data[].suitability_tier` | Latest IAB Tech Lab brand-suitability tier assigned to the show. |
| `data[].format.avg_episode_minutes` | Mean duration of an episode in minutes. |
| `data[].format.episodes_per_week` | Average number of episodes published per week over the trailing 90 days. |
| `data[].format.guest_frequency` | Frequency category indicating how often episodes include guests, such as 'rare' or 'occasional'. |
| `data[].speakers[].role` | Detected role of the speaker on the show, such as 'HOST'. |
| `cursor` | Opaque pagination cursor string to fetch the subsequent page of results. |

### Notes

- Pagination is handled using the opaque `cursor` parameter returned in the response, along with `has_more` indicating if additional pages exist.
- This endpoint matches show-level metadata only; use [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) to search spoken episode transcripts.
- To resolve platform-specific identifiers like Apple, Spotify, or YouTube IDs directly into show records, use [particle/podcasts-lookup](/apis/particle/podcasts-lookup).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-search.json`](../../../catalog/models/particle/podcasts-search.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-search
