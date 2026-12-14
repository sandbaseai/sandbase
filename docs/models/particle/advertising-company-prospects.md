# Particle Advertising Company Prospects API: pricing, parameters and code examples

`particle/advertising-company-prospects` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use as a buy-side prospect list: where an advertiser could go next, with the shows it already buys as the reason.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/advertising-company-prospects", "id": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/advertising-company-prospects', {'id': 'nvidia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/advertising-company-prospects", {
  "id": "nvidia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/advertising-company-prospects", sandbase.Params{
	"id": "nvidia",
})
```

Same call via the path form: `POST /v1/api/particle/advertising-company-prospects` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `include` | string |  | Pass via to attach, per recommendation, the company's own shows that led to it.  |
| `language` | string |  | Only shows in this ISO 639-1 language.  |
| `min_score` | number |  | Only recommendations at or above this score, within the 200 strongest.  |

## Details

The Particle Advertising Company Prospects API returns recommended podcast shows where a specified company does not currently advertise. It ranks candidate shows by their relatedness to the podcasts where the brand already runs placements. A company identifier such as a slug, domain, or ID is required.

### Use cases

- Identify prospective podcast ad buys that match the audience profile of a brand's current campaigns.
- Help media planners pitch relevant, unpenetrated podcasts to existing podcast advertisers.
- Benchmark which shows competitors could expand into based on their existing sponsorship footprints.
- Filter prospective podcast venues by minimum relatedness score and broadcast language.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/advertising-company-prospects" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `include` | string | No | Pass via to attach, per recommendation, the company's own shows that led to it. |
| `min_score` | number | No | Only recommendations at or above this score, within the 200 strongest. |
| `language` | string | No | Only shows in this ISO 639-1 language. |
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
        "id": "5Q7sjGPXVcknbrhsYbc0aI",
        "image_url": "https://cdn.particle.pro/url/media/b2215dd3-dd25-574b-bf71-12c13dac9eaa/270e49e33c6e59cc5b818ff5ec620a76707cf2e9d3fe7ff20375dd6ef3047bc1",
        "popularity": 0.9942337971828589,
        "publisher": {
          "id": "15okNnnRAnZjaAGDEdmkR0",
          "name": "IGN & Geek Media",
          "slug": "ign-geek-media"
        },
        "slug": "game-scoop",
        "title": "Game Scoop!"
      },
      "score": 0.9998323911979613
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of prospect results. |
| `has_more` | A boolean indicating whether additional prospective shows are available. |
| `data[].band` | A categorical strength indicator for the recommendation, such as 'strong'. |
| `data[].score` | A numeric relatedness score indicating how closely the prospect matches the company's current ad venues. |
| `data[].podcast.id` | The unique identifier of the recommended podcast. |
| `data[].podcast.title` | The title of the recommended podcast show. |
| `data[].podcast.slug` | The URL-friendly slug of the recommended podcast show. |
| `data[].podcast.popularity` | A normalized floating-point number representing the overall popularity of the show. |
| `data[].podcast.publisher.name` | The name of the publisher or network that produces the recommended show. |

### Notes

- Accepts a company identifier as an alphanumeric ID, slug (e.g., 'nvidia'), or domain name (e.g., 'nvidia.com').
- Returns an empty `data` array if the specified company has no recorded podcast advertising activity.
- Pagination is handled using the opaque `cursor` field; all initial filters must be repeated on subsequent requests.
- To view podcasts where the brand currently advertises instead of recommendations, query [particle/advertising-company-shows](/apis/particle/advertising-company-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/advertising-company-prospects.json`](../../../catalog/models/particle/advertising-company-prospects.json) · Store page: https://www.sandbase.ai/model/particle/advertising-company-prospects
