# Particle People Guest API: pricing, parameters and code examples

`particle/people-guest` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use when the question is about someone as a podcast guest: how often they appear, where, and since when.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guest", "id": "ryan-day"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest', {'id': 'ryan-day'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest", {
  "id": "ryan-day"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest", sandbase.Params{
	"id": "ryan-day",
})
```

Same call via the path form: `POST /v1/api/particle/people-guest` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |

## Details

This endpoint returns a single person's guest profile along with lifetime podcast appearance statistics and their most frequent show appearances. It requires an identifier parameter, which accepts a person slug, a knowledge-graph entity slug, or an encoded person ID. The response includes biographical summaries, external links, aggregate speaking time, and distributions across political bias and content suitability tiers.

### Use cases

- Assess a guest's recent activity and total appearance frequency before booking them on a show.
- Analyze the content suitability and political bias distribution across a speaker's podcast history.
- Identify the specific podcasts on which an individual appears most frequently.
- Retrieve biographical details, social profile links, and knowledge-graph mappings for a public figure.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ryan-day"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "Head football coach at Ohio State University (since 2019), led the Buckeyes to the 2024 national championship.",
  "detailed_description": "Ryan Patrick Day is an American football coach and former college football player. He is the 24th and current head football coach at Ohio State University, a...",
  "external_links": [
    {
      "identifier": "day.ryan",
      "platform": {
        "display_name": "Instagram",
        "name": "instagram",
        "type": "social_profile"
      },
      "url": "https://www.instagram.com/day.ryan/"
    }
  ],
  "id": "6f4FefbjfX4Nll78K0yAMB",
  "knowledge_graph_entity": {
    "id": "4cdLogADQpwycpL",
    "slug": "ryan-day",
    "wikipedia_url": "https://en.wikipedia.org/wiki/Ryan_Day"
  },
  "name": "Ryan Day",
  "slug": "ryan-day",
  "sports": {
    "sports": [
      "American football"
    ],
    "teams": [
      {
        "entity_slug": "ohio-state-buckeyes-football",
        "leagues": [
          "Big Ten Conference"
        ],
        "name": "Ohio State Buckeyes football",
        "role": "coach",
        "start_year": 2019
      }
    ]
  },
  "stats": {
    "appearance_count": 3233,
    "appearances_by_bias": {
      "EXTREME_RIGHT": 1,
      "NOT_POLITICAL": 3232
    },
    "appearances_by_suitability_tier": {
      "LIMITED": 7,
      "SAFE": 3224,
      "SENSITIVE": 2
    },
    "distinct_podcasts": 22,
    "first_appearance_at": "2022-09-07T12:31:55Z",
    "last_appearance_at": "2026-10-16T19:34:33Z",
    "total_speaking_seconds": 2129196.257739995
  },
  "top_podcasts": [
    {
      "appearance_count": 3199,
      "first_appearance_at": "2026-07-24T22:00:46Z",
      "last_appearance_at": "2026-08-06T14:29:07Z",
      "podcast": {
        "id": "6t77aEnITVV8HhsMrImwZE",
        "image_url": "https://cdn.particle.pro/url/media/e25966b0-97e9-5c25-b884-b3b325b0b7f0/ed21346a787697cf12c6d3acf94680ed380d7ab9534cf6d58aff0f215cd3b673",
        "slug": "the-buckeye-scoop",
        "title": "The Buckeye Scoop"
      },
      "suitability_tier": "SAFE"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `slug` | The URL-friendly unique identifier string for the person. |
| `external_links[].url` | The direct web address to the person's verified external social media profile or platform page. |
| `stats.appearance_count` | The total number of podcast episode appearances recorded for this person. |
| `stats.distinct_podcasts` | The number of unique podcast shows the person has appeared on as a guest. |
| `stats.total_speaking_seconds` | The cumulative duration of the person's speaking time across all appearances, measured in seconds. |
| `stats.first_appearance_at` | The ISO 8601 UTC timestamp of the person's earliest recorded podcast appearance. |
| `stats.appearances_by_suitability_tier` | Key-value map showing the count of appearances grouped by brand suitability tier (such as SAFE, LIMITED, or SENSITIVE). |
| `top_podcasts[].appearance_count` | The total number of times the guest has appeared on this particular show. |
| `top_podcasts[].podcast.title` | The display title of the podcast show. |

### Notes

- The request identifier accepts a person slug (recommended), a knowledge-graph slug, or an internal entity ID.
- Timestamps are formatted as ISO 8601 UTC strings, and aggregate speaking duration is reported as a floating-point number in seconds.
- This endpoint provides aggregated stats and summary show rankings; use [particle/people-guest-appearances](/apis/particle/people-guest-appearances) to fetch individual episode records.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest.json`](../../../catalog/models/particle/people-guest.json) · Store page: https://www.sandbase.ai/model/particle/people-guest
