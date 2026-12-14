# ScrapeCreators Facebook Profile Reels API: pricing, parameters and code examples

`scrapecreators/facebook-profile-reels` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches up to 10 reels per request from a public Facebook page.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/facebook-profile-reels", "url": "https://www.facebook.com/zuck"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/facebook-profile-reels', {'url': 'https://www.facebook.com/zuck'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/facebook-profile-reels", {
  "url": "https://www.facebook.com/zuck"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/facebook-profile-reels", sandbase.Params{
	"url": "https://www.facebook.com/zuck",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/facebook-profile-reels` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Facebook page URL.  |
| `cursor` | string |  | To paginate through to the next page.  |
| `next_page_id` | string |  | To paginate through to the next page.  |

## Details

This API retrieves up to 10 reels published by a public Facebook page or profile, including video URLs, view counts, runtimes, and author information. It requires the public profile URL in the request body. Paged results are fetched by passing back pagination tokens returned in the response.

### Use cases

- Track video view counts and engagement metrics across public Facebook brand pages.
- Extract direct video media URLs and cover thumbnails for media backup pipelines.
- Monitor audio tracks and music attribution used in short-form video campaigns.
- Analyze reel upload frequency and duration trends for public creator accounts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-profile-reels" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.facebook.com/zuck"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Facebook page URL. |
| `next_page_id` | string | No | To paginate through to the next page. |
| `cursor` | string | No | To paginate through to the next page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "AQHTEq7MFKbT6O2IyjsO21T_YjpqLDREbCEneNAFmFEPZjkxmuADxAnkSVGkT5L4RLtEnpAo7e_ydYewM1qZg62Zvw",
  "next_page_id": "YXBwX2NvbGxlY3Rpb246cGZiaWQwR2s4M0tBTFlSUmV1YmdRQUZxSFZvVmFOdFB6c016bjNXRFI0a3JUQ2V6cm1DeTdFM2ZFRDNLdjRwYnlzc0txSmtacGpoc2ZVZDQyM3V0VVZabA==",
  "reels": [
    {
      "author": {
        "id": "4",
        "image": "https://scontent-den2-1.xx.fbcdn.net/v/t39.30808-1/824997889_10117988912521901_6461829225333448476_n.jpg?stp=c365.27.1364.1364a_cp0_dst-jpg_tt6&cstp=mx1364x1...",
        "is_verified": true,
        "name": "Mark Zuckerberg",
        "url": "https://www.facebook.com/zuck"
      },
      "creation_time": "2026-11-27T00:26:13.000Z",
      "description": "Tried a new strategy and got Muse to smoke my turkey this year. It turned out so well that Priscilla immediately yielded our annual competition and asked Mus...",
      "feedback_id": "ZmVlZGJhY2s6cGZiaWQwMkJOUzRIaVZadjVFcEVDS0pWV3d4S052MXF4YUhEWTVHdm9TOG1nOFl6c3M2cTJXbmJMUGlkaVhWU01lQnJRS25s",
      "id": "UzpfSTQ6Vks6MTU1ODE1NDQwMjc0MTY0NQ==",
      "is_paid_partnership": null,
      "music": {
        "id": "29161894036836162",
        "track_title": "Mark Zuckerberg · Original audio"
      },
      "play_time_in_ms": 22346,
      "post_id": "10118272070026991",
      "thumbnail": "https://scontent-den2-1.xx.fbcdn.net/v/t51.71878-10/930975880_3710752539123449_62683544758158572_n.jpg?stp=dst-jpg_tt6&cstp=mx640x1136&ctp=s640x1136&_nc_cat=...",
      "url": "https://www.facebook.com/reel/1558154402741645",
      "video_id": "1558154402741645",
      "video_url": "https://video-den2-1.xx.fbcdn.net/o1/v/t2/f2/m367/AQPMorljKHA_IfZwSjeJqwMk6T17Nt2wiInOwHgHuBZ20n-iE2NOCYQkRq1i9_TKhpl0YOq6ogNIteAUCGSYpFJp5YMyNW-Uy2FYWDGudg....",
      "view_count": 15000000
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | Pagination token to pass into the cursor parameter for fetching the next set of reels. |
| `next_page_id` | Identifier used alongside or in place of the cursor for pagination. |
| `reels[].creation_time` | Publication timestamp of the reel in ISO 8601 format. |
| `reels[].description` | Caption or text description associated with the reel. |
| `reels[].play_time_in_ms` | Duration of the reel video expressed in milliseconds. |
| `reels[].view_count` | Total count of views recorded for the reel. |
| `reels[].video_url` | Direct URL to access and download the reel video file. |
| `reels[].thumbnail` | Direct URL to the preview thumbnail image of the reel. |
| `reels[].music.track_title` | Title and artist attribution for the audio track used in the video. |
| `reels[].author.is_verified` | Boolean flag indicating whether the posting profile has a verified badge. |

### Notes

- Requests require a valid Facebook profile or page link in the `url` parameter, such as `https://www.facebook.com/zuck`.
- Pagination is handled by passing the returned `cursor` or `next_page_id` values into subsequent requests.
- Each request returns a maximum of 10 items in the `reels` list.
- To fetch standard timeline feed updates instead of short-form video reels, use [scrapecreators/facebook-profile-posts](/apis/scrapecreators/facebook-profile-posts).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-profile-reels.json`](../../../catalog/models/scrapecreators/facebook-profile-reels.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-profile-reels
