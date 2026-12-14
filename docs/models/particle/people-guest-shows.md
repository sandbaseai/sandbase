# Particle People Guest Shows API: pricing, parameters and code examples

`particle/people-guest-shows` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Use for the set of shows behind a guest rather than the episodes: which shows book them and how often.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/people-guest-shows", "id": "ryan-day"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/people-guest-shows', {'id': 'ryan-day'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/people-guest-shows", {
  "id": "ryan-day"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/people-guest-shows", sandbase.Params{
	"id": "ryan-day",
})
```

Same call via the path form: `POST /v1/api/particle/people-guest-shows` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |

## Details

This API returns the list of distinct podcast shows that a specified guest has appeared on, aggregated with total appearance counts, first and last appearance dates, and suitability ratings. It requires a person identifier, which can be a person slug, knowledge-graph entity slug, or encoded person ID. Optional parameters allow controlling page size and paginating through results using a cursor.

### Use cases

- Identify which podcast shows most frequently invite a specific guest.
- Evaluate the brand safety and suitability tiers of the shows where a guest regularly appears.
- Determine the date range and recency of a guest's appearances across different podcast series.
- Research a prospective guest's podcast footprint to assess audience reach and show alignment.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/people-guest-shows" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "ryan-day"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Person slug (recommended), the person's knowledge-graph entity slug, or the encoded person id. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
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
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | An array of podcast show appearance summaries for the requested person. |
| `data[].appearance_count` | The total number of episodes of the show that feature this guest. |
| `data[].first_appearance_at` | The ISO 8601 timestamp of the guest's earliest recorded appearance on the show. |
| `data[].last_appearance_at` | The ISO 8601 timestamp of the guest's most recent appearance on the show. |
| `data[].podcast.id` | The unique identifier string for the podcast show. |
| `data[].podcast.image_url` | The public HTTPS URL for the podcast show's artwork image. |
| `data[].podcast.slug` | The URL-safe slug identifier for the podcast show. |
| `data[].podcast.title` | The display title of the podcast show. |
| `data[].suitability_tier` | The content safety classification assigned to the show, such as SAFE or LIMITED. |
| `has_more` | A boolean indicating whether additional pages of results are available. |

### Notes

- Pass a person slug, knowledge-graph slug, or encoded ID via the `id` field.
- Paginate through results by passing the opaque `cursor` string from previous responses along with the identical request filters.
- To view individual episode records rather than show-level aggregations, use [particle/people-guest-appearances](/apis/particle/people-guest-appearances).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/people-guest-shows.json`](../../../catalog/models/particle/people-guest-shows.json) · Store page: https://www.sandbase.ai/model/particle/people-guest-shows
