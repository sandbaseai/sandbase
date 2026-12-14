# ScrapeCreators Instagram Search Reels API: pricing, parameters and code examples

`scrapecreators/instagram-search-reels` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Use this when you only want Google-indexed Instagram reels matching a keyword or phrase, with optional date filters and pagination.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/instagram-search-reels", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/instagram-search-reels', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/instagram-search-reels", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/instagram-search-reels", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/instagram-search-reels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | The page number to return. Must be between 1 and 11; page 12 or greater returns a 400 response.  |
| `query` | string | yes | The keyword to search for.  |
| `date_posted` | string |  | Google-indexed date window (last-week, last-month, last-year). Hour/day windows are not supported; Google does not index Instagram reels reliably enough in those windows.  |

## Details

A list under reels, one row per item. The response also carries success. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Use this when you only want Google-indexed Instagram reels matching a keyword or phrase, with optional date filters and pagination. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/instagram-search-reels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | The keyword to search for. |
| `date_posted` | string | No | Google-indexed date window (last-week, last-month, last-year). Hour/day windows are not supported; Google does not index Instagram reels reliably enough in those windows. |
| `page` | number | No | The page number to return. Must be between 1 and 11; page 12 or greater returns a 400 response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "reels": [
    {
      "id": "<id>",
      "__typename": "<__typename>",
      "shortcode": "<shortcode>",
      "url": "<url>",
      "caption": "<caption>",
      "thumbnail_src": "<thumbnail_src>",
      "display_url": "<display_url>",
      "video_url": "<video_url>",
      "has_audio": false,
      "accessibility_caption": "<accessibility_caption>",
      "product_type": "<product_type>",
      "video_duration": 0,
      "clips_music_attribution_info": {},
      "is_video": false,
      "owner": {},
      "taken_at": "<taken_at>",
      "is_ad": false,
      "like_count": 0,
      "is_affiliate": false,
      "is_paid_partnership": false
    }
  ]
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-search-reels.json`](../../../catalog/models/scrapecreators/instagram-search-reels.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-search-reels
