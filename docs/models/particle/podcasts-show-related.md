# Particle Podcasts Show Related API: pricing, parameters and code examples

`particle/podcasts-show-related` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for shows like this one: competitive sets, a listener's next show, or the peer set a sponsor or guest pitch cites.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/podcasts-show-related", "id": "the-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/podcasts-show-related', {'id': 'the-daily'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/podcasts-show-related", {
  "id": "the-daily"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/podcasts-show-related", sandbase.Params{
	"id": "the-daily",
})
```

Same call via the path form: `POST /v1/api/particle/podcasts-show-related` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass basis to attach, per result, the signals behind the pairing: content similarity, shared topics, shared guests by name, same publisher, shared sponsors.  |
| `language` | string |  | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA.  |
| `min_score` | number |  | Only results at or above this fused score; the band field is the recommended way to filter.  |
| `min_popularity` | number |  | Only shows at or above this popularity percentile.  |
| `suitability_tier` | string |  | Only shows whose latest brand-suitability assessment is this IAB Tech Lab tier. Shows never assessed are excluded when set.  |
| `publishing_status` | string |  | Only active (episode in the last 90 days) or dormant shows.  |
| `exclude_same_publisher` | boolean |  | Drop shows from the source show's own publisher.  |

## Details

This API returns a ranked list of podcasts related to a specified show, ordered by similarity. Each result includes a calibrated relationship band, a fused similarity score, and basic show metadata. It requires a podcast identifier, such as a Particle ID, canonical slug, or numeric Apple collection ID.

### Use cases

- Build 'listeners also listen to' recommendation lists on podcast show pages.
- Generate competitive sets for benchmarking show performance and audience overlap.
- Identify adjacent peer shows when building sponsor pitch lists.
- Find relevant sister podcasts for guest cross-promotions and outreach.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/podcasts-show-related" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "the-daily"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Podcast slug (for example all-in), Particle id, or numeric Apple collection id. Take slugs from responses; a constructed slug returns 404. |
| `include` | string | No | Pass basis to attach, per result, the signals behind the pairing: content similarity, shared topics, shared guests by name, same publisher, shared sponsors. |
| `min_score` | number | No | Only results at or above this fused score; the band field is the recommended way to filter. |
| `language` | string | No | ISO 639-1 language code, for example en or fr. Matches the primary subtag, so fr covers fr-CA. |
| `publishing_status` | string | No | Only active (episode in the last 90 days) or dormant shows. |
| `suitability_tier` | string | No | Only shows whose latest brand-suitability assessment is this IAB Tech Lab tier. Shows never assessed are excluded when set. |
| `min_popularity` | number | No | Only shows at or above this popularity percentile. |
| `exclude_same_publisher` | boolean | No | Drop shows from the source show's own publisher. |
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
      "podcast": {
        "id": "4NAc4Hf8cc0yNMn1ZsqXfX",
        "image_url": "https://cdn.particle.pro/url/media/8fb4fca7-8980-5961-911c-48cb3f92feb3/943d2c230d5da10f172e4753a7cc70477cb9338138b429bebe1965f63d4d4778",
        "popularity": 0.9907442869909358,
        "publisher": {
          "id": "2o6ePRcSNxUaxZwQBeb7M1",
          "name": "The New York Times",
          "slug": "the-new-york-times"
        },
        "slug": "the-headlines",
        "title": "The Headlines"
      },
      "score": 0.9998204708099365
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Opaque pagination cursor token used to retrieve the next page of results. |
| `has_more` | Indicates whether additional related shows are available on subsequent pages. |
| `data[].band` | Calibrated relationship category, with values such as strong, moderate, or weak. |
| `data[].score` | Fused similarity score between the input show and the matched show, scaled from 0 to 1. |
| `data[].podcast.id` | Particle unique identifier for the related podcast show. |
| `data[].podcast.title` | Display title of the related podcast. |
| `data[].podcast.slug` | Canonical URL slug for the related podcast. |
| `data[].podcast.popularity` | Popularity score of the podcast expressed as a percentile between 0 and 1. |
| `data[].podcast.publisher.name` | Name of the network or organization that publishes the podcast. |

### Notes

- Filter downstream logic using data[].band rather than raw data[].score values.
- The id parameter accepts a Particle ID, Apple collection ID, or slug; slugs must come directly from previous API responses rather than manual string construction.
- Paginate using the cursor parameter while keeping all other filter parameters identical across requests.
- To fetch full profile details for any related show, pass its identifier to [particle/podcasts-show](/apis/particle/podcasts-show).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/podcasts-show-related.json`](../../../catalog/models/particle/podcasts-show-related.json) · Store page: https://www.sandbase.ai/model/particle/podcasts-show-related
