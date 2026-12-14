# Particle Podcasts Show API: pricing, parameters and code examples

`particle/podcasts-show` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use when a search or an episode record gave you a podcast id and the full show record is needed, including the publisher to go up to and the slug every other show capability takes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `include` | string |  | Optional sections, comma-separated: related (five most related shows), recommended_guests (five bookable guests), recommended_sponsors (five prospective advertisers; premium-grade).  |
| `topic_limit` | number |  | How many aggregated topics to return; 0 for none.  |

## Details

The Particle Podcasts Show API returns comprehensive metadata for a single podcast, including its title, publisher, episode metrics, format analysis, speakers, and content classifications. It requires a show identifier passed as a Particle ID, canonical slug, or Apple collection ID. Optional parameters allow callers to adjust topic limits and embed related shows, guests, or sponsors directly into the response.

### Use cases

- Populate a show profile page with publishing schedules, total episode counts, and host bios.
- Resolve a numeric Apple collection ID or Particle ID into canonical slugs for down-funnel API calls.
- Evaluate brand safety and editorial positioning using the show's suitability tier and political bias labels.
- Extract host and recurring speaker entities along with their appearance counts across episodes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `topic_limit` | number | No | How many aggregated topics to return; 0 for none. |
| `include` | string | No | Optional sections, comma-separated: related (five most related shows), recommended_guests (five bookable guests), recommended_sponsors (five prospective advertisers; premium-grade). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bias": "LEANS_LEFT",
  "description": "This is what the news should sound like. The biggest stories of our time, told by the best journalists in the world. Hosted by Michael Barbaro, Rachel Abrams...",
  "episode_count": 3063,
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
  "publisher": {
    "id": "2o6ePRcSNxUaxZwQBeb7M1",
    "name": "The New York Times",
    "slug": "the-new-york-times"
  },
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
        "type": {
          "name": "Person",
          "slug": "person"
        },
        "wikipedia_url": "https://en.wikipedia.org/wiki/Michael_Barbaro"
      },
      "name": "Michael Barbaro",
      "occurrences": 1902,
      "role": "HOST"
    }
  ],
  "suitability_tier": "LIMITED",
  "title": "The Daily",
  "topics": [
    {
      "ancestry": "Politics",
      "ancestry_path": "GtizK",
      "episode_count": 2142,
      "id": "4FZ4EFh",
      "name": "Politics",
      "slug": "politics"
    }
  ],
  "url": "https://feeds.simplecast.com/54nAGcIl"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `slug` | The canonical URL slug used to identify the show in subsequent API requests. |
| `publisher.name` | The name of the podcast network or media organization that publishes the show. |
| `format.avg_episode_minutes` | The average duration of an episode in minutes. |
| `format.episodes_per_week` | The average frequency of episode releases per week. |
| `suitability_tier` | The brand suitability rating assigned to the podcast, such as LIMITED. |
| `bias` | The evaluated political bias classification of the podcast content, such as LEANS_LEFT. |
| `speakers[].name` | The full name of an identified speaker or recurring host on the show. |
| `speakers[].occurrences` | The total number of episodes in which the identified speaker has appeared. |
| `topics[].name` | The name of a subject category associated with the podcast episodes. |
| `topics[].episode_count` | The number of episodes within the show tagged with the specific topic. |

### Notes

- The id parameter accepts a Particle ID, an Apple collection ID, or a valid slug; manually constructed slugs will return a 404 error if not verified via search or lookup.
- The include parameter accepts a comma-separated list of sections (related, recommended_guests, recommended_sponsors) to expand the response with additional entity arrays.
- Use topic_limit to control the number of aggregated topics returned, or set it to 0 to omit topics entirely.
- To retrieve the feed of individual episodes for the resolved show, query [particle/podcasts-show-episodes](/apis/particle/podcasts-show-episodes) using the returned slug.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show.json`](../../../catalog/models/particle/podcasts-show.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show
