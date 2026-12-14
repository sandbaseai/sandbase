# Influencers.club Creators Enrich Raw API: pricing, parameters and code examples

`influencers-club/creators-enrich-raw` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.016 per call · **Modes:** sync

Enrich by handle raw.

## Pricing

- **$0.016 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/creators-enrich-raw", "handle": "nasa", "platform": "discord"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/creators-enrich-raw', {'handle': 'nasa', 'platform': 'discord'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/creators-enrich-raw", {
  "handle": "nasa",
  "platform": "discord"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/creators-enrich-raw", sandbase.Params{
	"handle": "nasa",
	"platform": "discord",
})
```

Same call via the path form: `POST /v1/api/influencers-club/creators-enrich-raw` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string | yes | Handle.  |
| `platform` | string | yes | Platform.  |

## Details

Complete upstream JSON response; pagination is explicit and optional fields may be absent or null.

### When to use

Enrich by handle raw. One upstream call, 8 Firecrawl credits per call. Pagination is explicit; no automatic enrichment or follow-up calls. Reference: https://docs.influencers.club/openapi/enrich-by-handle-raw/public_v1_creators_enrich_handle_raw_create

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/creators-enrich-raw" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa", "platform": "discord"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Handle. |
| `platform` | string | Yes | Platform. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "instagram": {
      "biography": "Making the seemingly impossible, possible. ✨",
      "exists": true,
      "follower_count": 104369295,
      "following_count": 90,
      "full_name": "NASA",
      "is_business_account": true,
      "is_private": false,
      "is_verified": true,
      "links_in_bio": [
        "https://www.nasa.gov"
      ],
      "post_data": [
        {
          "caption": "Fire burn and cauldron bubble 🫧",
          "created_at": "2026-10-28T14:24:30",
          "engagement": {
            "comments": 416,
            "likes": 109565
          },
          "hashtags": [
            "#Nebula"
          ],
          "post_id": "4017953995096374853",
          "post_url": "https://instagram.com/p/DfCo97ZlL5F",
          "product_type": "feed"
        }
      ],
      "userid": "528817151",
      "username": "nasa",
      "video_content_creator": true
    }
  }
}
```

### Notes

- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.016 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/creators-enrich-raw.json`](../../../catalog/models/influencers-club/creators-enrich-raw.json) · Store page: https://www.sandbase.ai/model/influencers-club/creators-enrich-raw
