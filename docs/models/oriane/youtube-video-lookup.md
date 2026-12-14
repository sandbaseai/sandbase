# Oriane Youtube Video Lookup API: pricing, parameters and code examples

`oriane/youtube-video-lookup` · data API · Oriane · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.084 per call · **Modes:** sync

Resolve a canonical YouTube post/video URL against Oriane's index.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.084)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/youtube-video-lookup", "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('oriane/youtube-video-lookup', {'url': 'https://www.youtube.com/watch?v=jNQXAC9IVRw'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("oriane/youtube-video-lookup", {
  "url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "oriane/youtube-video-lookup", sandbase.Params{
	"url": "https://www.youtube.com/watch?v=jNQXAC9IVRw",
})
```

Same call via the path form: `POST /v1/api/oriane/youtube-video-lookup` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical YouTube watch?v=, /shorts/, /live/, /post/ or youtu.be/ URL. Other short links are unsupported.  |
| `projection` | string |  | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero.  |

## Details

This API retrieves indexed data for a single YouTube video, Short, live stream, or community post using its canonical URL. Callers provide the post URL and an optional projection level to control the depth of returned metadata. Depending on the projection, results range from core identity fields to engagement rates, audience metrics, and transcripts.

### Use cases

- Look up engagement and audience metrics for a specific YouTube video URL.
- Retrieve transcripts and rich content metadata for an indexed YouTube Short.
- Check whether a YouTube video exists within the Oriane dataset before running deeper analysis.
- Extract the associated channel profile URL and post metrics for a community post.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/oriane/youtube-video-lookup" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=jNQXAC9IVRw"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical YouTube watch?v=, /shorts/, /live/, /post/ or youtu.be/ URL. Other short links are unsupported. |
| `projection` | string | No | Response detail and price per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. Empty results cost zero. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "aggregations": {
      "averageEngagementRatePerFollowers": null,
      "averageEngagementRatePerViews": null,
      "averageInteractionsCount": null,
      "averageLikesCount": null,
      "averageViewsCount": null,
      "averageViewsRatePerFollowers": null,
      "totalInteractionsCount": null,
      "totalLikesCount": null,
      "totalViewsCount": null
    },
    "results": []
  },
  "message": "Oriane was unable to resolve this URL in its index.",
  "metadata": {
    "executionTime": 61,
    "pagination": {
      "limit": 1,
      "offset": 0,
      "totalCount": 0
    },
    "timestamp": 1797196981956
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.aggregations.averageEngagementRatePerFollowers` | The average engagement rate calculated relative to channel subscriber count, or null if unindexed. |
| `data.aggregations.averageEngagementRatePerViews` | The average engagement rate calculated relative to total video views, or null if unindexed. |
| `data.aggregations.averageInteractionsCount` | The mean number of total interactions recorded for the resolved content. |
| `data.aggregations.totalLikesCount` | The total count of likes across the matched post. |
| `data.aggregations.totalViewsCount` | The total number of views accumulated by the video. |
| `data.results` | An array containing at most one matched post record, which is empty if the URL is not in the index. |
| `message` | A status string describing the resolution outcome, such as notifying when a URL is absent from the index. |
| `metadata.executionTime` | The processing duration for the request in milliseconds. |
| `metadata.pagination.totalCount` | The total number of matched records found in the index, which is either 0 or 1. |
| `metadata.timestamp` | The Unix timestamp in milliseconds indicating when the query was processed. |

### Notes

- Accepted URL formats include standard watch links (watch?v=), /shorts/, /live/, /post/, and youtu.be/ links; non-standard short links are not supported.
- Queries only search pre-indexed records; unindexed URLs return an empty results list and do not initiate automatic background ingestion.
- Each request returns at most one record in the results array with limit capped at 1.
- To discover posts using broader criteria rather than a direct URL, refer to [oriane/youtube-posts-search](/apis/oriane/youtube-posts-search) or look up channel metadata via [oriane/youtube-profile-lookup](/apis/oriane/youtube-profile-lookup).
- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/youtube-video-lookup.json`](../../../catalog/models/oriane/youtube-video-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/youtube-video-lookup
