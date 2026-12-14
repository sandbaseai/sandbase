# ScrapeCreators Pinterest Board API: pricing, parameters and code examples

`scrapecreators/pinterest-board` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches a paginated list of pins from a Pinterest board by URL, returning each pin's id, description, title, images, board info, pin_join annotations, and aggregated_pin_data.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/pinterest-board", "url": "https://www.pinterest.com/nasa/earth/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/pinterest-board', {'url': 'https://www.pinterest.com/nasa/earth/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/pinterest-board", {
  "url": "https://www.pinterest.com/nasa/earth/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/pinterest-board", sandbase.Params{
	"url": "https://www.pinterest.com/nasa/earth/",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/pinterest-board` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The URL of the board to get.  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response. Retains pins[].aggregated_pin_data.aggregated_stats.saves and pins[].pin_join.visual_annotation when Pinterest supplies them; these native save counts and keyword…  |
| `cursor` | string |  | The cursor to get the next page of results.  |

## Details

The ScrapeCreators Pinterest Board API returns a paginated list of pins and metadata from a specified Pinterest board. It requires the URL of the board and accepts an optional pagination cursor and a trim flag to filter nested response objects.

### Use cases

- Archive all pin descriptions, links, and visual labels from a specific brand or creator board.
- Monitor engagement metrics such as saves and repin counts across pins in a curated board.
- Extract full-resolution image URLs and auto-generated alt text for visual content analysis.
- Discover outbound destination links and referral traffic tags associated with board pins.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/pinterest-board" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.pinterest.com/nasa/earth/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The URL of the board to get. |
| `cursor` | string | No | The cursor to get the next page of results. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. Retains pins[].aggregated_pin_data.aggregated_stats.saves and pins[].pin_join.visual_annotation when Pinterest supplies them; these native save counts and keyword labels are not guaranteed for every pin. Only these nested leaves are retained, not the full aggregated_pin_data or pin_join objects. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "Y2JZakk0ZUU1WWQzaE5hbEUxVFVSTk0wMXFUVEJPVkZWNFQwUk5NVXRyWkZKVVEzQTRUbnBSZWsxdFRURk5iVkUwVFVSVmVWbHFUbWhOVkUwelRWZFJNRTF0U1hoTmVtYzBUVVJaZUUxVVRUSlBWR3N6V2xSQ...",
  "pins": [
    {
      "access": [],
      "aggregated_pin_data": {
        "aggregated_stats": {
          "done": 0,
          "saves": 18
        },
        "creator_analytics": null,
        "did_it_data": {
          "details_count": 0,
          "images_count": 0,
          "rating": -1,
          "recommend_scores": [
            {
              "count": 0,
              "score": 1
            }
          ],
          "recommended_count": 0,
          "responses_count": 0,
          "tags": [],
          "type": "aggregateddiditdata",
          "user_count": 0,
          "videos_count": 0
        },
        "id": "5237487168458379074",
        "is_shop_the_look": false,
        "node_id": "QWdncmVnYXRlZFBpbkRhdGE6NTIzNzQ4NzE2ODQ1ODM3OTA3NA=="
      },
      "alt_text": null,
      "attribution": null,
      "auto_alt_text": "a polar bear standing on top of ice floes",
      "board": {
        "collaborated_by_me": false,
        "followed_by_me": false,
        "id": "142567213143145496",
        "is_collaborative": false,
        "layout": "default",
        "name": "Earth",
        "node_id": "Qm9hcmQ6MTQyNTY3MjEzMTQzMTQ1NDk2",
        "owner": {
          "full_name": "NASA",
          "id": "142567281862381039",
          "image_medium_url": "https://i.pinimg.com/75x75_RS/37/a1/75/37a175e6d2431425576f0b8f81389394.jpg",
          "image_small_url": "https://i.pinimg.com/30x30_RS/37/a1/75/37a175e6d2431425576f0b8f81389394.jpg",
          "is_primary_website_verified": true,
          "is_verified_merchant": false,
          "node_id": "VXNlcjoxNDI1NjcyODE4NjIzODEwMzk=",
          "username": "nasa",
          "verified_identity": {
            "verified": true
          }
        },
        "privacy": "public",
        "type": "board",
        "url": "/nasa/earth/"
      },
      "call_to_action_text": null,
      "campaign_id": null,
      "carousel_data": null,
      "category": "",
      "collection_pin": null,
      "created_at": "Thu, 16 Jun 2022 18:20:42 +0000",
      "creator_analytics": null,
      "description": "As human-caused climate change warms the planet and Arctic sea ice melts away, polar bears are scrambling to find ground to stand on.",
      "digital_media_source_type": null,
      "domain": "nasa.gov",
      "dominant_color": "#a4b7ca",
      "done_by_me": false,
      "embed": null,
      "favorite_user_count": 0,
      "favorited_by_me": false,
      "grid_affiliate_disclosure": null,
      "grid_attribution": {
        "full_name": "NASA",
        "id": "142567281862381039",
        "image_medium_url": "https://i.pinimg.com/75x75_RS/37/a1/75/37a175e6d2431425576f0b8f81389394.jpg",
        "image_small_url": "https://i.pinimg.com/30x30_RS/37/a1/75/37a175e6d2431425576f0b8f81389394.jpg",
        "is_primary_website_verified": true,
        "is_verified_merchant": false,
        "node_id": "VXNlcjoxNDI1NjcyODE4NjIzODEwMzk=",
        "username": "nasa",
        "verified_identity": {
          "verified": true
        }
      },
      "grid_title": "Subpopulation of Greenland Polar Bears Found by NASA-Funded Study - NASA",
      "has_been_boost_promoted": false,
      "id": "142567144444507395",
      "image_crop": {
        "max_y": 1,
        "min_y": 0
      },
      "image_signature": "17664853e56a6b68e5fa9ad24f5732d0",
      "images": {
        "136x136": {
          "height": 136,
          "url": "https://i.pinimg.com/136x136/17/66/48/17664853e56a6b68e5fa9ad24f5732d0.jpg",
          "width": 136
        },
        "170x": {
          "height": 157,
          "url": "https://i.pinimg.com/236x/17/66/48/17664853e56a6b68e5fa9ad24f5732d0.jpg",
          "width": 236
        },
        "236x": {
          "height": 157,
          "url": "https://i.pinimg.com/236x/17/66/48/17664853e56a6b68e5fa9ad24f5732d0.jpg",
          "width": 236
        },
        "474x": {
          "height": 315,
          "url": "https://i.pinimg.com/474x/17/66/48/17664853e56a6b68e5fa9ad24f5732d0.jpg",
          "width": 474
        },
        "736x": {
          "height": 490,
          "url": "https://i.pinimg.com/736x/17/66/48/17664853e56a6b68e5fa9ad24f5732d0.jpg",
          "width": 736
        },
        "orig": {
          "height": 1333,
          "url": "https://i.pinimg.com/originals/17/66/48/17664853e56a6b68e5fa9ad24f5732d0.jpg",
          "width": 2000
        }
      },
      "insertion_id": null,
      "is_downstream_promotion": false,
      "is_eligible_for_pdp": false,
      "is_eligible_for_pre_loved_goods_label": false,
      "is_eligible_for_related_products": false,
      "is_go_linkless": false,
      "is_oos_product": false,
      "is_promoted": false,
      "is_quick_promotable": false,
      "is_quick_promotable_by_pinner": false,
      "is_repin": false
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | An opaque string token used to retrieve the next page of board pins. |
| `pins[].id` | The unique numerical identifier for the Pinterest pin as a string. |
| `pins[].created_at` | The timestamp when the pin was created, formatted as RFC 2822. |
| `pins[].description` | The author-provided text description for the pin. |
| `pins[].link` | The external target URL that the pin directs users to when clicked. |
| `pins[].repin_count` | The total number of times the pin has been repinned or saved by users. |
| `pins[].aggregated_pin_data.aggregated_stats.saves` | The total number of native saves aggregated across all instances of the pin. |
| `pins[].images.orig.url` | The direct URL to the original, unscaled image uploaded for the pin. |
| `pins[].pin_join.visual_annotation[]` | A list of platform-detected visual topic labels and descriptive keywords for the pin's imagery. |
| `pins[].board.owner.username` | The Pinterest username of the account that owns the board. |

### Notes

- Pagination is handled sequentially by passing the returned `cursor` string into the subsequent request.
- Setting `trim` to `true` strips out the full `aggregated_pin_data` and `pin_join` trees, keeping only `aggregated_stats.saves` and `visual_annotation` when provided by Pinterest.
- To look up single pin records instead of entire boards, refer to [scrapecreators/pinterest-pin](/apis/scrapecreators/pinterest-pin), or use [scrapecreators/pinterest-search-pins](/apis/scrapecreators/pinterest-search-pins) to query pins by keyword.
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/pinterest-board.json`](../../../catalog/models/scrapecreators/pinterest-board.json) · Store page: https://www.sandbase.ai/model/scrapecreators/pinterest-board
