# Influencers.club Content Posts API: pricing, parameters and code examples

`influencers-club/content-posts` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.02 per call · **Modes:** sync

Creator Posts.

## Pricing

- **$0.02 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/content-posts", "platform": "instagram", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/content-posts', {'platform': 'instagram', 'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/content-posts", {
  "platform": "instagram",
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/content-posts", sandbase.Params{
	"platform": "instagram",
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/influencers-club/content-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `count` | number |  | Count.  |
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |
| `pagination_token` | string |  | pagination token  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Creator Posts. One upstream call, 10 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/creator-posts/public_v1_creators_content_posts_create

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/content-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform": "instagram", "handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Count. |
| `pagination_token` | string | No | pagination token |
| `platform` | string | Yes | Platform. |
| `handle` | string | Yes | Handle. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "items": [
      {
        "caption": "I guess is time to retire #learnfromkhaby #comedy 🥊",
        "engagement": {
          "comments": 7623,
          "likes": 309173,
          "views": 4695998
        },
        "media_id": "7697307919943060767",
        "taken_at": 1792161981,
        "url": "https://www.tiktok.com/@khaby.lame/video/7697307919943060767?lang=en"
      }
    ],
    "more_available": true,
    "next_token": "1791477076703",
    "num_results": 2,
    "status": "ok"
  }
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/content-posts.json`](../../../catalog/models/influencers-club/content-posts.json) · Store page: https://www.sandbase.ai/model/influencers-club/content-posts
