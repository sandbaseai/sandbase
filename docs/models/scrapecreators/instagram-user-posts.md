# ScrapeCreators Instagram User Posts API: pricing, parameters and code examples

`scrapecreators/instagram-user-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Returns a paginated feed of a user's public Instagram posts, including reels, photos, videos, and carousels.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/instagram-user-posts", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/instagram-user-posts', {'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/instagram-user-posts", {
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/instagram-user-posts", sandbase.Params{
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/instagram-user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true to get a trimmed response.  |
| `handle` | string | yes | Instagram handle.  |
| `next_max_id` | string |  | Cursor to get next page of results.  |

## Details

A list under items, one row per item. The response also carries success, next_max_id, num_results, more_available, user. Pass back as next_max_id for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Returns a paginated feed of a user's public Instagram posts, including reels, photos, videos, and carousels. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/instagram-user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | Instagram handle. |
| `next_max_id` | string | No | Cursor to get next page of results. |
| `trim` | boolean | No | Set to true to get a trimmed response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "items": [
    {
      "id": "<id>",
      "code": "<code>",
      "media_type": 0,
      "taken_at": 0,
      "caption": {},
      "play_count": 0,
      "ig_play_count": 0,
      "comment_count": 0,
      "like_count": 0,
      "display_uri": "<display_uri>",
      "user": {},
      "owner": {},
      "image_versions2": {},
      "product_type": "<product_type>",
      "is_paid_partnership": false,
      "video_sticker_locales": [],
      "video_versions": [],
      "video_duration": 0,
      "has_audio": false,
      "url": "<url>"
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-user-posts.json`](../../../catalog/models/scrapecreators/instagram-user-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-user-posts
