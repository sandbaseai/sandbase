# ScrapeCreators Tiktok Video Comments API: pricing, parameters and code examples

`scrapecreators/tiktok-video-comments` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches comments on a TikTok video by URL — useful for reading audience reactions, replies, and engagement.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/tiktok-video-comments", "url": "<url>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/tiktok-video-comments', {'url': '<url>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/tiktok-video-comments", {
  "url": "<url>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/tiktok-video-comments", sandbase.Params{
	"url": "<url>",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/tiktok-video-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | TikTok video URL.  |
| `trim` | boolean |  | Set to true to get a trimmed response.  |
| `cursor` | number |  | Cursor to get more comments. Get 'cursor' from previous response.  |

## Details

A list under comments, one row per item. The response also carries success, cursor, total. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches comments on a TikTok video by URL — useful for reading audience reactions, replies, and engagement. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/tiktok-video-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "<url>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | TikTok video URL. |
| `cursor` | number | No | Cursor to get more comments. Get 'cursor' from previous response. |
| `trim` | boolean | No | Set to true to get a trimmed response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comments": [
    {
      "aweme_id": "<aweme_id>",
      "text": "<text>",
      "user": {},
      "create_time": 0,
      "reply_comment_total": 0,
      "digg_count": 0,
      "comment_language": "<comment_language>"
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/tiktok-video-comments.json`](../../../catalog/models/scrapecreators/tiktok-video-comments.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-video-comments
