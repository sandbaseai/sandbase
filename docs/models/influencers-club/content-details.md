# Influencers.club Content Details API: pricing, parameters and code examples

`influencers-club/content-details` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.04 per call · **Modes:** sync

Post Details.

## Pricing

- **$0.04 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/content-details", "platform": "instagram", "post_id": "4017953995096374853"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/content-details', {'platform': 'instagram', 'post_id': '4017953995096374853'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/content-details", {
  "platform": "instagram",
  "post_id": "4017953995096374853"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/content-details", sandbase.Params{
	"platform": "instagram",
	"post_id": "4017953995096374853",
})
```

Same call via the path form: `POST /v1/api/influencers-club/content-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `post_id` | string | yes | post id  |
| `platform` | string | yes | Platform.  |
| `content_type` | string |  | What to return for the post: data (default; post stats, author, caption), comments, transcript (video or Reels), or audio (Instagram Reels and TikTok).  |
| `pagination_token` | string |  | pagination token  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Post Details. One upstream call, 10 Firecrawl credits per call (20 for a TikTok transcript, 0 when it comes back empty). Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/post-details/public_v1_creators_content_details_create

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/content-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "instagram", "post_id": "4017953995096374853"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `platform` | string | Yes | Platform. |
| `content_type` | string | No | What to return for the post: data (default; post stats, author, caption), comments, transcript (video or Reels), or audio (Instagram Reels and TikTok). |
| `post_id` | string | Yes | post id |
| `pagination_token` | string | No | pagination token |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "author": {
      "id": "127905465618821121",
      "nickname": "Khabane lame",
      "unique_id": "khaby.lame"
    },
    "collect_count": 16444,
    "comment_count": 7625,
    "create_time": 1792169181,
    "digg_count": 309174,
    "duration": 9,
    "id": "7697307919943060767",
    "play_count": 4696021,
    "region": "US",
    "share_count": 32747,
    "title": "I guess is time to retire #learnfromkhaby #comedy 🥊"
  }
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.04 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/content-details.json`](../../../catalog/models/influencers-club/content-details.json) · Store page: https://www.sandbase.ai/model/influencers-club/content-details
