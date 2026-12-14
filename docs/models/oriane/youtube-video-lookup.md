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

Indexed YouTube posts/videos. Fields depend on projection: basic identity, default adds engagement rates and audience fields, full adds transcript and richer content fields. Includes profileUrl and postUrl when available.

### When to use

Resolve a canonical YouTube post/video URL against Oriane's index. YouTube uses the video, Short or community post ID. Empty results do not trigger ingestion. Priced per returned row: 2 credits per returned row at basic projection, 21 at default, 42 at full. A lookup returns at most one row, so a default lookup costs up to 21 credits. Empty results cost zero.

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

### Notes

- Data comes from Oriane and is returned as the source publishes it.

### Pricing

$0.084 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/oriane/youtube-video-lookup.json`](../../../catalog/models/oriane/youtube-video-lookup.json) · Store page: https://www.sandbase.ai/model/oriane/youtube-video-lookup
