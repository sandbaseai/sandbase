# ScrapeCreators Pinterest Search Pins API: pricing, parameters and code examples

`scrapecreators/pinterest-search-pins` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Searches Pinterest for pins matching a query, returning results with id, url, title, description, images, link, domain, board info, and pinner details.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/pinterest-search-pins", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/pinterest-search-pins', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/pinterest-search-pins", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/pinterest-search-pins", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/pinterest-search-pins` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `query` | string | yes | Search query.  |
| `cursor` | string |  | Cursor.  |

## Details

The ScrapeCreators Pinterest Search Pins API searches Pinterest for pins matching a text query. It returns a paginated list of pins including titles, descriptions, image renditions, parent board details, and pinner profile metadata. The endpoint accepts a required search query, an optional pagination cursor, and an optional trim flag.

### Use cases

- Discover trending visual styles and creative assets for a specific topic or keyword.
- Monitor how specific brand keywords or product names are shared across Pinterest boards.
- Collect high-resolution image URLs and alt text descriptions for training computer vision datasets.
- Find influential pinners and active community boards within a targeted niche.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/pinterest-search-pins" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query. |
| `cursor` | string | No | Cursor. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "Y2JVSG81V2sxcmNHRlpWM1J5VFVad1ZsWlVSbXRXTVVreVZWZHpOV0pIUlhoWFZFcFhVbnBXTTFWWGN6RlNhemxYVm14a1YxSllRbEpXYlhScllUQTFSMVZ1U2xaaVJuQlBXVlJPVTJWV1pISlhhM1JYVm10V...",
  "pins": [
    {
      "auto_alt_text": "an iced drink in a glass on top of a table next to a book and flowers",
      "board": {
        "board_order_modified_at": "Sun, 13 Dec 2026 10:40:18 +0000",
        "collaborating_users": [],
        "collaborator_count": 0,
        "cover_images": {
          "236x": {
            "url": "https://i.pinimg.com/236x/f6/bc/66/f6bc6654e641f6391764faa658739ea0.jpg",
            "width": 236
          }
        },
        "id": "1123296400750037720",
        "image_cover_hd_url": "https://i.pinimg.com/474x/f6/bc/66/f6bc6654e641f6391764faa658739ea0.jpg",
        "image_cover_url": "https://i.pinimg.com/200x150/f6/bc/66/f6bc6654e641f6391764faa658739ea0.jpg",
        "images": {
          "236x": [
            {
              "dominant_color": "#9C7C5B",
              "height": 354,
              "url": "https://i.pinimg.com/236x/86/53/f7/8653f7e4bbb60c82795425180f6979e1.jpg",
              "width": 236
            }
          ]
        },
        "is_collaborative": false,
        "name": "coffee lovers corner",
        "node_id": "Qm9hcmQ6MTEyMzI5NjQwMDc1MDAzNzcyMA==",
        "owner": {
          "follower_count": 1,
          "full_name": "chic everyday",
          "id": "1123296469466564522",
          "image_large_url": "https://i.pinimg.com/140x140_RS/98/3e/a6/983ea638bc5ddcf87de00adaf09d6086.jpg",
          "image_medium_url": "https://i.pinimg.com/75x75_RS/98/3e/a6/983ea638bc5ddcf87de00adaf09d6086.jpg",
          "image_small_url": "https://i.pinimg.com/30x30_RS/98/3e/a6/983ea638bc5ddcf87de00adaf09d6086.jpg",
          "is_ads_only_profile": false,
          "is_verified_merchant": false,
          "node_id": "VXNlcjoxMTIzMjk2NDY5NDY2NTY0NTIy",
          "username": "Chiceveryday008",
          "verified_identity": {}
        },
        "pin_count": 10,
        "pin_thumbnail_urls": [
          "https://i.pinimg.com/150x150/56/21/58/5621587cbe395bf98a3aa6f51f0a99c2.jpg"
        ],
        "section_count": 0,
        "type": "board",
        "url": "/Chiceveryday008/coffee-lovers-corner/"
      },
      "created_at": "Fri, 04 Dec 2026 11:19:58 +0000",
      "description": "Enjoy the perfect slow morning with this aesthetic iced latte ☕🤎 A creamy homemade iced coffee served in a beautiful ribbed glass with a glass straw, surroun...",
      "domain": "Uploaded by user",
      "grid_title": "Aesthetic Iced Latte | Cozy Coffee & Slow Morning Inspiration",
      "id": "1123296332097609728",
      "images": {
        "170x": {
          "height": 354,
          "url": "https://i.pinimg.com/236x/86/53/f7/8653f7e4bbb60c82795425180f6979e1.jpg",
          "width": 236
        },
        "236x": {
          "height": 354,
          "url": "https://i.pinimg.com/236x/86/53/f7/8653f7e4bbb60c82795425180f6979e1.jpg",
          "width": 236
        },
        "474x": {
          "height": 711,
          "url": "https://i.pinimg.com/474x/86/53/f7/8653f7e4bbb60c82795425180f6979e1.jpg",
          "width": 474
        },
        "736x": {
          "height": 1104,
          "url": "https://i.pinimg.com/736x/86/53/f7/8653f7e4bbb60c82795425180f6979e1.jpg",
          "width": 736
        },
        "orig": {
          "height": 1536,
          "url": "https://i.pinimg.com/originals/86/53/f7/8653f7e4bbb60c82795425180f6979e1.png",
          "width": 1024
        }
      },
      "is_promoted": false,
      "node_id": "UGluOjExMjMyOTYzMzIwOTc2MDk3Mjg=",
      "pinner": {
        "follower_count": 1,
        "full_name": "chic everyday",
        "id": "1123296469466564522",
        "image_large_url": "https://i.pinimg.com/140x140_RS/98/3e/a6/983ea638bc5ddcf87de00adaf09d6086.jpg",
        "image_medium_url": "https://i.pinimg.com/75x75_RS/98/3e/a6/983ea638bc5ddcf87de00adaf09d6086.jpg",
        "image_small_url": "https://i.pinimg.com/30x30_RS/98/3e/a6/983ea638bc5ddcf87de00adaf09d6086.jpg",
        "is_ads_only_profile": false,
        "is_verified_merchant": false,
        "node_id": "VXNlcjoxMTIzMjk2NDY5NDY2NTY0NTIy",
        "username": "Chiceveryday008",
        "verified_identity": {}
      },
      "seo_alt_text": "an iced drink in a glass on top of a table next to a book and flowers",
      "story_pin_data": {
        "has_affiliate_products": false,
        "has_product_pins": false,
        "id": "4092003191348293056",
        "metadata": {
          "canvas_aspect_ratio": 0.6666666666666666,
          "compatible_version": "0.16.0",
          "is_compatible": false,
          "is_editable": false,
          "is_promotable": true,
          "pin_image_signature": "8653f7e4bbb60c82795425180f6979e1",
          "pin_title": "Aesthetic Iced Latte | Cozy Coffee & Slow Morning Inspiration",
          "root_pin_id": "e1_AfqPShzPHOe99eBdILlbHDepV-tNHBe97oiC_4Jn1GvO8b2UnrQ0ZA",
          "root_user_id": "1123296469466564522",
          "version": "0.16.0"
        },
        "node_id": "U3RvcnlQaW5EYXRhOjQwOTIwMDMxOTEzNDgyOTMwNTY=",
        "page_count": 1,
        "pages": [
          {
            "blocks": [
              {
                "block_style": "...",
                "block_type": 2,
                "image_signature": "8653f7e4bbb60c82795425180f6979e1",
                "text": "",
                "tracking_id": "4091998769678446464",
                "type": "story_pin_image_block"
              }
            ],
            "id": "3512490510",
            "image_signature": "8653f7e4bbb60c82795425180f6979e1",
            "image_signature_adjusted": "8653f7e4bbb60c82795425180f6979e1",
            "layout": 0,
            "music_attributions": [],
            "should_mute": false,
            "style": {
              "background_color": "#a07d58"
            },
            "type": "storypinpage"
          }
        ],
        "static_page_count": 1,
        "total_video_duration": 0,
        "type": "storypindata"
      },
      "title": "Aesthetic Iced Latte | Cozy Coffee & Slow Morning Inspiration",
      "url": "https://www.pinterest.com/pin/1123296332097609728"
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string used to retrieve the next page of search results. |
| `pins[].id` | The unique numerical identifier of the pin as a string. |
| `pins[].title` | The user-provided title or headline for the pin. |
| `pins[].description` | The text description associated with the pin. |
| `pins[].created_at` | The publication timestamp of the pin in RFC 2822 format. |
| `pins[].images.orig.url` | The direct URL to the original full-resolution image. |
| `pins[].board.id` | The unique numerical identifier of the board where the pin is saved. |
| `pins[].board.name` | The title of the Pinterest board containing the pin. |
| `pins[].pinner.username` | The Pinterest username of the user who posted the pin. |
| `pins[].pinner.follower_count` | The total number of Pinterest users following the authoring pinner. |

### Notes

- Pagination is handled by passing the returned `cursor` string value into the `cursor` parameter on subsequent requests.
- Setting the `trim` request parameter to `true` returns a simplified response object with fewer nested metadata fields.
- To retrieve individual pin or board records directly by identifier, use [scrapecreators/pinterest-pin](/apis/scrapecreators/pinterest-pin) or [scrapecreators/pinterest-board](/apis/scrapecreators/pinterest-board).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/pinterest-search-pins.json`](../../../catalog/models/scrapecreators/pinterest-search-pins.json) · Store page: https://www.sandbase.ai/model/scrapecreators/pinterest-search-pins
