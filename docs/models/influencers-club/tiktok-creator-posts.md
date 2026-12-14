# Influencers.club Tiktok Creator Posts API: pricing, parameters and code examples

`influencers-club/tiktok-creator-posts` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.016 per call · **Modes:** sync

Creator Posts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.016)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/tiktok-creator-posts", "url": "https://www.instagram.com/mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/tiktok-creator-posts', {'url': 'https://www.instagram.com/mkbhd'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/tiktok-creator-posts", {
  "url": "https://www.instagram.com/mkbhd"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/tiktok-creator-posts", sandbase.Params{
	"url": "https://www.instagram.com/mkbhd",
})
```

Same call via the path form: `POST /v1/api/influencers-club/tiktok-creator-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical TikTok profile URL, such as https://www.tiktok.com/@mrbeast. Short links are unsupported.  |
| `count` | number |  | Count.  |
| `pagination_token` | string |  | pagination token  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Creator Posts. One upstream call, 8 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/creator-posts/public_v1_creators_content_posts_create Platform is fixed to TikTok; pass the canonical TikTok profile URL as url.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/tiktok-creator-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical TikTok profile URL, such as https://www.tiktok.com/@mrbeast. Short links are unsupported. |
| `count` | number | No | Count. |
| `pagination_token` | string | No | pagination token |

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

$0.016 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/tiktok-creator-posts.json`](../../../catalog/models/influencers-club/tiktok-creator-posts.json) · Store page: https://www.sandbase.ai/model/influencers-club/tiktok-creator-posts
