# Particle Podcasts Episode Related API: pricing, parameters and code examples

`particle/podcasts-episode-related` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for who else covered this: the same story or subject on other shows, optionally within a week of the episode.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-episode-related", "id": "3YghED6frj1YbGrSP9GfGl"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-episode-related', {'id': '3YghED6frj1YbGrSP9GfGl'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-episode-related", {
  "id": "3YghED6frj1YbGrSP9GfGl"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-episode-related", sandbase.Params{
	"id": "3YghED6frj1YbGrSP9GfGl",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-episode-related` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass basis to attach the signals behind each match: content similarity, shared entities, topics, news story, guests, and days apart.  |
| `same_podcast` | boolean |  | Admit episodes of the same show. Off by default: a show's own episodes are its episode list.  |
| `published_within_days` | number |  | Only episodes published within this many days of the query episode, either side. A short window (7 to 30) answers who else covered this story.  |

## Details

This API returns episodes from other podcast shows that cover the same story or topic as a specified episode, ranked by calibrated similarity. It requires an episode ID or slug and supports optional filtering by publication time window and show origin. If the source episode has not been processed for content similarity yet, the response returns an empty list.

### Use cases

- Find other podcast episodes reporting on the same news event within a specific multi-day window.
- Recommend cross-show episode listening paths based on content overlap rather than shared channel subscriptions.
- Cluster media coverage across different podcast publishers for narrative and sentiment analysis.
- Identify competing sports or political commentary shows discussing the same match or press briefing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-episode-related" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "3YghED6frj1YbGrSP9GfGl"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Episode slug or id: episode.id on a search match, or id on an episode list row. A podcast slug is not an episode id. |
| `same_podcast` | boolean | No | Admit episodes of the same show. Off by default: a show's own episodes are its episode list. |
| `published_within_days` | number | No | Only episodes published within this many days of the query episode, either side. A short window (7 to 30) answers who else covered this story. |
| `include` | string | No | Pass basis to attach the signals behind each match: content similarity, shared entities, topics, news story, guests, and days apart. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "band": "strong",
      "episode": {
        "id": "7jsjbJwvhGD1TLA6Lu0iDU",
        "podcast": {
          "id": "d0t1JxBTR29vRLeNK2a5T",
          "image_url": "https://cdn.particle.pro/url/media/14acf49e-039a-530d-9f3e-9add19a78ab3/ab03a2c7477430edeba340cc2406ba37aaecd5be5a78b540843a8f1613cf8bd3",
          "popularity": 0.5002127750117026,
          "slug": "the-gooner-factory",
          "title": "The Gooner Factory"
        },
        "published_at": "2026-12-13T17:30:00Z",
        "slug": "things-just-took-a-turn-at-arsenal-4-1",
        "title": "Things Just Took a Turn at Arsenal... 4-1",
        "web_url": "https://radar.particle.pro/podcasts/the-gooner-factory/episodes/things-just-took-a-turn-at-arsenal-4-1"
      },
      "score": 0.9948319537102774
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque pagination token to pass in subsequent requests to retrieve the next set of results. |
| `has_more` | A boolean indicating whether additional matching episodes are available beyond the current page. |
| `data[].score` | The calibrated similarity score between the matched episode and the query episode, where higher values represent closer relevance. |
| `data[].band` | A categorical classification of the match strength, such as 'strong'. |
| `data[].episode.id` | The unique identifier string of the matched episode. |
| `data[].episode.title` | The headline title of the matched episode. |
| `data[].episode.published_at` | The ISO 8601 UTC timestamp indicating when the matched episode was released. |
| `data[].episode.podcast.title` | The name of the podcast show that published the matched episode. |
| `data[].episode.podcast.popularity` | A decimal score representing the relative popularity metric of the show. |
| `data[].episode.web_url` | The canonical web URL linking to the episode's detail page. |

### Notes

- The `id` parameter accepts an episode ID or episode slug, which can be retrieved using [particle/podcasts-episodes-search](/apis/particle/podcasts-episodes-search) or [particle/podcasts-episode](/apis/particle/podcasts-episode).
- Episodes from the same show are excluded by default; set `same_podcast` to true to include them alongside external matches.
- Use `published_within_days` with values between 7 and 30 to restrict results to immediate topical coverage around the release date.
- Paginate using the opaque `cursor` string while keeping all other query filters identical between page requests.
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-episode-related.json`](../../../catalog/models/particle/podcasts-episode-related.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-episode-related
