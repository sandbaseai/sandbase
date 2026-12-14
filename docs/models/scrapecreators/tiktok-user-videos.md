# ScrapeCreators Tiktok User Videos API: pricing, parameters and code examples

`scrapecreators/tiktok-user-videos` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Fetches videos posted by a TikTok user, sortable by latest or most popular — use this to get a creator's video feed or TikToks.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/tiktok-user-videos", "handle": "nasa"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/tiktok-user-videos', {'handle': 'nasa'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/tiktok-user-videos", {
  "handle": "nasa"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/tiktok-user-videos", sandbase.Params{
	"handle": "nasa",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/tiktok-user-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `handle` | string | yes | TikTok handle.  |
| `region` | string |  | Country code passed to the profile-feed source. Defaults to US. If a profile should have videos but returns none, try another relevant two-letter country code. Changing this value does not guarantee that…  |
| `sort_by` | string |  | What to sort by.  |
| `user_id` | string |  | TikTok user id. Use this for faster responses.  |
| `max_cursor` | string |  | Cursor to get more videos. Get 'max_cursor' from previous response.  |

## Details

One object. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Fetches videos posted by a TikTok user, sortable by latest or most popular — use this to get a creator's video feed or TikToks. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/tiktok-user-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `handle` | string | Yes | TikTok handle. |
| `user_id` | string | No | TikTok user id. Use this for faster responses. |
| `sort_by` | string | No | What to sort by. |
| `max_cursor` | string | No | Cursor to get more videos. Get 'max_cursor' from previous response. |
| `region` | string | No | Country code passed to the profile-feed source. Defaults to US. If a profile should have videos but returns none, try another relevant two-letter country code. Changing this value does not guarantee that region-restricted posts will appear. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "success": false,
  "aweme_list": [],
  "max_cursor": 0
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/tiktok-user-videos.json`](../../../catalog/models/scrapecreators/tiktok-user-videos.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-user-videos
