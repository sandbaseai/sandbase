# Influencers.club Tiktok Video Details API: pricing, parameters and code examples

`influencers-club/tiktok-video-details` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.04 per call · **Modes:** sync

Post Details.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.04)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/tiktok-video-details", "url": "https://www.instagram.com/mkbhd"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/tiktok-video-details', {'url': 'https://www.instagram.com/mkbhd'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/tiktok-video-details", {
  "url": "https://www.instagram.com/mkbhd"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/tiktok-video-details", sandbase.Params{
	"url": "https://www.instagram.com/mkbhd",
})
```

Same call via the path form: `POST /v1/api/influencers-club/tiktok-video-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical TikTok video URL, such as https://www.tiktok.com/@khaby.lame/video/7697307919943060767. Short links are unsupported.  |
| `content_type` | string |  | What to return for the video: data (default; video stats, author, caption), comments, transcript, or audio.  |
| `pagination_token` | string |  | pagination token  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Post Details. One upstream call, 10 Firecrawl credits per call (20 for a TikTok transcript, 0 when it comes back empty). Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/post-details/public_v1_creators_content_details_create Platform is fixed to TikTok; pass the canonical TikTok video URL as url.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/tiktok-video-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/mkbhd"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical TikTok video URL, such as https://www.tiktok.com/@khaby.lame/video/7697307919943060767. Short links are unsupported. |
| `content_type` | string | No | What to return for the video: data (default; video stats, author, caption), comments, transcript, or audio. |
| `pagination_token` | string | No | pagination token |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {}
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.04 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/tiktok-video-details.json`](../../../catalog/models/influencers-club/tiktok-video-details.json) · Store page: https://www.sandbase.ai/model/influencers-club/tiktok-video-details
