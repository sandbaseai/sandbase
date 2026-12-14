# Particle Podcasts List API: pricing, parameters and code examples

`particle/podcasts-list` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to browse shows by attribute rather than by name: a topic, a language, a brand-suitability tier, a length band, a cadence, an ad-free or interview format.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-list"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-list', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-list", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-list", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/particle/podcasts-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `slug` | string |  | Exact slug of one show.  |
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

Returns a paginated list of podcast shows filtered by structural and metadata attributes, such as language, publishing cadence, episode duration, and brand safety. All request parameters are optional, defaulting to sorting by global popularity percentile when no query or custom sort order is provided. Use this endpoint to browse catalogues by podcast characteristics rather than searching by name.

### Use cases

- Find active podcasts in a specific language that publish at least three episodes per week.
- Identify interview-format shows with discovered video versions for multimedia ad placements.
- Screen for shows that meet a specific IAB Tech Lab brand-suitability tier above a popularity percentile threshold.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `slug` | string | No | Exact slug of one show. |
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
      "bias": "LEANS_LEFT",
      "description": "This is what the news should sound like. The biggest stories of our time, told by the best journalists in the world. Hosted by Michael Barbaro, Rachel Abrams...",
      "episode_count": 3062,
      "explicit": false,
      "format": {
        "avg_episode_minutes": 33,
        "episodes_per_week": 7.08,
        "guest_frequency": "always",
        "has_ads": true,
        "has_video": true,
        "publishing_status": "active",
        "signals": [
          "interview"
        ]
      },
      "id": "1T88vwYCcGD71j6IkLI3SQ",
      "image_url": "https://cdn.particle.pro/url/media/304b84f0-07b0-5265-b6b7-da5cf5aeb56e/379b8d1e88f8ce672addc53d842e9bb358aa77187c9613ef47e58803e738d14c",
      "language": "en",
      "political_context": "US",
      "popularity": 1,
      "slug": "the-daily",
      "speakers": [
        {
          "entity": {
            "description": "American journalist",
            "id": "1GmOP1C2z6MgHjwT6f",
            "image_url": "https://cdn.particle.pro/url/media/kge/g/11h4_dzp1q/484a5fea7d44d219d6ffa6d8d987c6ab32b6b66104e2bb152bc0db081463daea",
            "name": "Michael Barbaro",
            "person": {
              "id": "6QhDYKhLxfEe7j856znKEt"
            },
            "slug": "michael-barbaro",
            "wikipedia_url": "https://en.wikipedia.org/wiki/Michael_Barbaro"
          },
          "name": "Michael Barbaro",
          "occurrences": 1902,
          "role": "HOST"
        }
      ],
      "suitability_tier": "LIMITED",
      "title": "The Daily",
      "url": "https://feeds.simplecast.com/54nAGcIl"
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].id` | The unique identifier for the podcast show. |
| `data[].popularity` | Global popularity percentile rank expressed as a decimal number between 0 and 1. |
| `data[].format.avg_episode_minutes` | The average duration of an episode in minutes. |
| `data[].format.episodes_per_week` | Average number of episodes published per week calculated over the trailing 90 days. |
| `data[].format.guest_frequency` | Detected frequency of episode guest appearances, such as 'always' or 'rare'. |
| `data[].format.signals` | Array of detected production formats, such as 'interview' or 'solo_narrated'. |
| `data[].suitability_tier` | The most recent IAB Tech Lab brand-suitability assessment tier, such as 'LIMITED' or 'SENSITIVE'. |
| `data[].speakers[].occurrences` | The total number of episodes in which the speaker has been detected. |
| `cursor` | Opaque pagination string to pass in the cursor parameter for fetching the next page. |
| `has_more` | Boolean indicating whether additional records matching the query are available. |

### Notes

- Pagination is handled via the opaque `cursor` string; repeat the original query parameters alongside the cursor when fetching subsequent pages.
- To look up a show directly by name instead of browsing by attributes, use [particle/podcasts-search](/apis/particle/podcasts-search).
- Filtering by `suitability_tier` excludes any podcasts that have not undergone brand-suitability assessment.
- Multiple values can be provided as comma-separated lists for parameters such as `guest_frequency` and `format_signal`.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-list.json`](../../../catalog/models/particle/podcasts-list.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-list
