# Particle Bias Publishers by Bucket API: pricing, parameters and code examples

`particle/bias-publishers-by-bucket` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use for which publishers carry the most shows of one lean: the flip of a publisher's own bias profile.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/bias-publishers-by-bucket", "result": "NOT_POLITICAL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/bias-publishers-by-bucket', {'result': 'NOT_POLITICAL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/bias-publishers-by-bucket", {
  "result": "NOT_POLITICAL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/bias-publishers-by-bucket", sandbase.Params{
	"result": "NOT_POLITICAL",
})
```

Same call via the path form: `POST /v1/api/particle/bias-publishers-by-bucket` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | count ranks by shows in the bucket; share by their fraction of the analysed catalogue.  |
| `limit` | number |  | Maximum records to return.  |
| `cursor` | string |  | Opaque cursor from a previous page. Omit for the first page; return the same filters with it.  |
| `result` | string | yes | The bias bucket: one of NOT_POLITICAL, EXTREME_LEFT, LEFT, LEANS_LEFT, CENTER, LEANS_RIGHT, RIGHT, EXTREME_RIGHT.  |
| `min_count` | number |  | Only publishers with at least this many shows in the bucket.  |
| `political_context` | string |  | Restrict the corpus to one political framework before aggregating.  |

## Details

The Particle Bias Publishers by Bucket API returns podcast publishers ranked by their volume or share of shows classified under a specific political bias bucket. It requires a target bias classification such as NOT_POLITICAL, CENTER, or LEANS_LEFT, with optional parameters to scope by political context framework or minimum show counts. The endpoint outputs catalog statistics per publisher along with sample podcast identifiers.

### Use cases

- Identify podcast publishers with the largest catalog of non-political programming for brand-safe advertising campaigns.
- Rank publishers based on their proportion of left- or right-leaning podcasts within a specific political context like the US.
- Find potential publisher partners whose show catalog skews predominantly toward centrist political content.
- Filter out niche publishers by setting minimum show thresholds to focus only on high-volume networks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/bias-publishers-by-bucket" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"result": "NOT_POLITICAL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `result` | string | Yes | The bias bucket: one of NOT_POLITICAL, EXTREME_LEFT, LEFT, LEANS_LEFT, CENTER, LEANS_RIGHT, RIGHT, EXTREME_RIGHT. |
| `political_context` | string | No | Restrict the corpus to one political framework before aggregating. |
| `min_count` | number | No | Only publishers with at least this many shows in the bucket. |
| `sort` | string | No | count ranks by shows in the bucket; share by their fraction of the analysed catalogue. |
| `limit` | number | No | Maximum records to return. |
| `cursor` | string | No | Opaque cursor from a previous page. Omit for the first page; return the same filters with it. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "r.4gfFCT",
  "data": [
    {
      "analyzed_podcasts": 366,
      "bucket_share": 0.8469945355191257,
      "podcast_count": 497,
      "podcasts_in_bucket": 310,
      "publisher": {
        "id": "bvj125PtZl0wGlioOSGOS",
        "name": "iHeartPodcasts",
        "slug": "iheartpodcasts"
      },
      "sample_podcast_ids": [
        "3pNnit7APvEtWR11ueLtyD"
      ]
    }
  ],
  "has_more": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the subsequent page of results, or null when no more pages exist. |
| `has_more` | A boolean indicating whether additional records matching the query are available. |
| `data[].analyzed_podcasts` | The total number of podcasts from this publisher that have undergone political bias analysis. |
| `data[].bucket_share` | The ratio of analyzed podcasts in the selected bias bucket relative to total analyzed podcasts, expressed as a decimal between 0 and 1. |
| `data[].podcast_count` | The total number of podcasts associated with the publisher in the database, including unanalyzed shows. |
| `data[].podcasts_in_bucket` | The total count of the publisher's analyzed podcasts that match the requested bias bucket. |
| `data[].publisher.id` | The unique alphanumeric identifier for the podcast publisher. |
| `data[].publisher.name` | The display name of the podcast publisher. |
| `data[].sample_podcast_ids` | An array of sample podcast string IDs belonging to this publisher within the specified bias bucket. |

### Notes

- The `result` parameter must be one of the defined bias buckets: NOT_POLITICAL, EXTREME_LEFT, LEFT, LEANS_LEFT, CENTER, LEANS_RIGHT, RIGHT, or EXTREME_RIGHT.
- Pagination is controlled using the opaque `cursor` parameter returned in the response, along with an optional `limit` parameter to set page size.
- Results can be ordered using the `sort` parameter by absolute show count (`count`) or catalogue proportion (`share`).
- To analyze the political distribution across a specific publisher's entire catalogue instead of by bucket, use [particle/bias-publisher](/apis/particle/bias-publisher) or inspect their individual shows via [particle/bias-publisher-shows](/apis/particle/bias-publisher-shows).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/bias-publishers-by-bucket.json`](../../../catalog/models/particle/bias-publishers-by-bucket.json) · Store page: https://www.sandbase.ai/model/particle/bias-publishers-by-bucket
