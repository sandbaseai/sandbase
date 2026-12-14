# ScrapeCreators Tiktok Search Videos API: pricing, parameters and code examples

`scrapecreators/tiktok-search-videos` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.002 per call · **Modes:** sync

Searches for TikTok videos by keyword or phrase — the general video search across all of TikTok.

## Pricing

- **$0.002 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/tiktok-search-videos", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/tiktok-search-videos', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/tiktok-search-videos", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/tiktok-search-videos", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/tiktok-search-videos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true to get a trimmed response.  |
| `query` | string | yes | Keyword to search for.  |
| `cursor` | number |  | Cursor to get more videos. Get 'cursor' from previous response.  |
| `region` | string |  | Note, this doesn't filter the tiktoks only in a specfic region, it puts the proxy there. Use it in case you want to scrape posts only available for some country. Use 2 letter country codes like US, GB, FR, etc.  |
| `sort_by` | string |  | Requested order forwarded upstream. Not reliably enforced — most-liked / date-posted may leave digg_count or create_time unsorted. When order matters, sort locally.  |
| `date_posted` | string |  | Requested post window forwarded upstream. Not reliably enforced — responses can include create_time outside the window (or match an unscoped call). When recency matters, filter create_time locally.  |

## Details

A list under search_item_list, one row per item. The response also carries success, cursor. Pass back as cursor for the next page. Fields are the vendor's own; vendor account fields are omitted.

### When to use

Searches for TikTok videos by keyword or phrase — the general video search across all of TikTok. 1 Firecrawl credits when ScrapeCreators charges its 1 credit; a cache hit or an uncharged empty page costs nothing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/tiktok-search-videos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Keyword to search for. |
| `date_posted` | string | No | Requested post window forwarded upstream. Not reliably enforced — responses can include create_time outside the window (or match an unscoped call). When recency matters, filter create_time locally. |
| `sort_by` | string | No | Requested order forwarded upstream. Not reliably enforced — most-liked / date-posted may leave digg_count or create_time unsorted. When order matters, sort locally. |
| `region` | string | No | Note, this doesn't filter the tiktoks only in a specfic region, it puts the proxy there. Use it in case you want to scrape posts only available for some country. Use 2 letter country codes like US, GB, FR, etc. |
| `cursor` | number | No | Cursor to get more videos. Get 'cursor' from previous response. |
| `trim` | boolean | No | Set to true to get a trimmed response. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "search_item_list": [
    {
      "aweme_id": "<aweme_id>",
      "desc": "<desc>",
      "desc_language": "<desc_language>",
      "region": "<region>",
      "statistics": {},
      "video": {},
      "author": {},
      "create_time": 0,
      "is_ad": false,
      "is_eligible_for_commission": false,
      "create_time_utc": "<create_time_utc>",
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
Machine-readable: [`catalog/models/scrapecreators/tiktok-search-videos.json`](../../../catalog/models/scrapecreators/tiktok-search-videos.json) · Store page: https://www.sandbase.ai/model/scrapecreators/tiktok-search-videos
