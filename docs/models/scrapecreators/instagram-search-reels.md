# ScrapeCreators Instagram Search Reels API: pricing, parameters and code examples

`scrapecreators/instagram-search-reels` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Use this when you only want Google-indexed Instagram reels matching a keyword or phrase, with optional date filters and pagination.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "next_page": 2,
  "reels": [
    {
      "__typename": "XDTGraphVideo",
      "caption": "Tiny Changes, Different Coffee ☕✨",
      "clips_music_attribution_info": {
        "artist_name": "dr.coffist",
        "audio_id": "27440136155661215",
        "should_mute_audio": false,
        "should_mute_audio_reason": "",
        "song_name": "Original audio",
        "uses_original_audio": true
      },
      "comment_count": 2291,
      "comments": [
        {
          "created_at": "2026-12-09T19:45:40.000Z",
          "id": "17952125706363584",
          "like_count": 0,
          "owner": {
            "full_name": "",
            "id": "71445326439",
            "is_verified": false,
            "profile_pic_url": "https://scontent-lga3-3.cdninstagram.com/v/t51.82787-19/744737847_17929503264382440_2025536436386059292_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=108&_nc_map=ur...",
            "username": "sayidumarov.v"
          },
          "text": "Coffe coffe coffe coffe😂😂"
        }
      ],
      "display_url": "https://scontent-lga3-3.cdninstagram.com/v/t51.71878-15/793457195_1421583583180581_7263658757290001001_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=111&_nc_map=urlgen_b...",
      "has_audio": true,
      "id": "3978777877408720951",
      "is_ad": false,
      "is_paid_partnership": false,
      "is_video": true,
      "like_count": 293177,
      "location": null,
      "owner": {
        "full_name": "Dr. Coffist",
        "id": "60899846377",
        "is_verified": false,
        "profile_pic_url": "https://scontent-lga3-2.cdninstagram.com/v/t51.82787-19/753989726_17984172969030378_548203586022242022_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=1&ig_cache_key=...",
        "username": "dr.coffist"
      },
      "product_type": "clips",
      "shortcode": "Dc3dWYnISg3",
      "taken_at": "2026-09-04T13:09:32.000Z",
      "thumbnail_src": "https://scontent-lga3-3.cdninstagram.com/v/t51.71878-15/793457195_1421583583180581_7263658757290001001_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=111&_nc_map=urlgen_b...",
      "url": "https://www.instagram.com/reel/Dc3dWYnISg3/",
      "video_duration": 32.484,
      "video_url": "https://scontent-lga3-2.cdninstagram.com/o1/v/t2/f2/m86/AQP84RR1kn502oRHmvJa5yIl9hoLclXBJJFC9RbrMa9KQfAasQOPWnmij945LQGKtBwtIQZzpijiICLfi_ygoDQtU0CufYC0femhj...",
      "video_view_count": 7412814
    }
  ],
  "success": true
}
```

### Notes

- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-search-reels.json`](../../../catalog/models/scrapecreators/instagram-search-reels.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-search-reels
