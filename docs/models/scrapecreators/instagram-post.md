# ScrapeCreators Instagram Post API: pricing, parameters and code examples

`scrapecreators/instagram-post` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches detailed metadata for a single Instagram post or reel by shortcode or URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/instagram-post", "url": "https://www.instagram.com/p/BsOGulcndj-/"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/instagram-post', {'url': 'https://www.instagram.com/p/BsOGulcndj-/'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/instagram-post", {
  "url": "https://www.instagram.com/p/BsOGulcndj-/"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/instagram-post", sandbase.Params{
	"url": "https://www.instagram.com/p/BsOGulcndj-/",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/instagram-post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Instagram post or reel URL.  |
| `trim` | boolean |  | Set to true to get a trimmed response.  |
| `region` | string |  | 2 letter country code to set the proxy in.  |
| `cache_max_age` | string |  | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the…  |
| `include_play_count` | boolean |  | Set to false to omit `video_play_count` and skip its additional fetch for a faster response. Defaults to true.  |

## Details

This API retrieves metadata for a single Instagram post or reel given its URL. The returned payload includes post details such as captions, like and comment counts, timestamps, media URLs, author profile information, and preview comments.

### Use cases

- Monitor engagement metrics such as like and comment counts on specific promotional posts.
- Archive caption text and high-resolution media URLs for specific Instagram posts.
- Inspect preview comments and commenter profiles to gauge initial community reactions.
- Verify post authorship, creation timestamps, and verification status for creator research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/instagram-post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.instagram.com/p/BsOGulcndj-/"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Instagram post or reel URL. |
| `region` | string | No | 2 letter country code to set the proxy in. |
| `trim` | boolean | No | Set to true to get a trimmed response. |
| `cache_max_age` | string | No | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the Caching page for details. |
| `include_play_count` | boolean | No | Set to false to omit `video_play_count` and skip its additional fetch for a faster response. Defaults to true. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "xdt_shortcode_media": {
      "__isXDTGraphMediaInterface": "XDTGraphImage",
      "__typename": "XDTGraphImage",
      "ai_label_info": null,
      "clips_music_attribution_info": null,
      "coauthor_producers": [],
      "comment_count": 3757002,
      "created_at": "2019-01-04T17:05:45.000Z",
      "display_url": "https://scontent-sea5-1.cdninstagram.com/v/t51.82787-15/625727639_18338153224242257_3827527793310630488_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_...",
      "edge_media_preview_comment": {
        "count": 3757002,
        "edges": [
          {
            "node": {
              "created_at": 1797262154,
              "edge_liked_by": {
                "count": 0
              },
              "id": "17876387205676020",
              "owner": {
                "full_name": "",
                "id": "43749215594",
                "is_verified": false,
                "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/v/t51.82787-19/892007407_18098401586463595_1539176975281195368_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=106&_nc_map=urlgen_bucketless&ig_cache_key=GO-zKjVrQ5B9ZkxAAGiJGNpNQVwVbmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=pG6xVwkK5HwQ7kNvwHb0P8N&_nc_oc=AdrS-hVeiLA2-xHQSbOmGoSPu2ycFfshAGF9Uc3mGvBvfd1YbJcBuikRj10wadKkSa8&_nc_zt=24&_nc_ht=scontent-sea5-1.cdninstagram.com&_nc_gid=oFbpM9MvyPR7j03JbcVyLg&_nc_ss=78789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQWmWpp9jKNVsKYfQEEmVxfMuYv1sFtVCgsIx7P0NVrGmQ&oe=6B25E2A4",
                "username": "mandalinaavcisi_58"
              },
              "text": "🔥🔥"
            }
          }
        ]
      },
      "edge_media_preview_like": {
        "count": 60148103,
        "edges": []
      },
      "edge_media_to_caption": {
        "edges": [
          {
            "node": {
              "created_at": "1546621545",
              "id": "1949525278281554174",
              "text": "Let’s set a world record together and get the most liked post on Instagram. Beating the current world record held by Kylie Jenner (18 million)! We got this 🙌..."
            }
          }
        ]
      },
      "edge_media_to_parent_comment": {
        "count": 3757002,
        "edges": [
          {
            "node": {
              "created_at": 1797262154,
              "edge_liked_by": {
                "count": 0
              },
              "id": "17876387205676020",
              "owner": {
                "full_name": "",
                "id": "43749215594",
                "is_verified": false,
                "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/v/t51.82787-19/892007407_18098401586463595_1539176975281195368_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=106&_nc_map=urlgen_bucketless&ig_cache_key=GO-zKjVrQ5B9ZkxAAGiJGNpNQVwVbmNDAQAB1501500j-ccb7-5&ccb=7-5&_nc_sid=669407&efg=eyJ2ZW5jb2RlX3RhZyI6InByb2ZpbGVfcGljLnd3dy4xMDgwLkMzIn0%3D&_nc_ohc=pG6xVwkK5HwQ7kNvwHb0P8N&_nc_oc=AdrS-hVeiLA2-xHQSbOmGoSPu2ycFfshAGF9Uc3mGvBvfd1YbJcBuikRj10wadKkSa8&_nc_zt=24&_nc_ht=scontent-sea5-1.cdninstagram.com&_nc_gid=oFbpM9MvyPR7j03JbcVyLg&_nc_ss=78789&_nc_ct=FQQ1Ciw8FQIVAgAAAA&oh=00_AQWmWpp9jKNVsKYfQEEmVxfMuYv1sFtVCgsIx7P0NVrGmQ&oe=6B25E2A4",
                "username": "mandalinaavcisi_58"
              },
              "text": "🔥🔥"
            }
          }
        ]
      },
      "edge_media_to_tagged_user": {
        "edges": []
      },
      "has_audio": false,
      "id": "1949525278281554174",
      "is_ad": false,
      "is_paid_partnership": null,
      "is_video": false,
      "like_and_view_counts_disabled": false,
      "location": null,
      "owner": {
        "full_name": "Just An Egg 🥚",
        "id": "10013772027",
        "is_verified": true,
        "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/v/t51.2885-19/457303548_1264782478234846_477750340754769289_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=110&_nc_map=urlge...",
        "username": "world_record_egg"
      },
      "product_type": null,
      "shortcode": "BsOGulcndj-",
      "taken_at_timestamp": 1546621545,
      "thumbnail_src": "https://scontent-sea5-1.cdninstagram.com/v/t51.82787-15/625727639_18338153224242257_3827527793310630488_n.jpg?stp=dst-jpg_e35_tt6&_nc_cat=104&_nc_map=urlgen_...",
      "video_duration": null,
      "video_url": null
    }
  },
  "extensions": {
    "is_final": true
  },
  "status": "ok",
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data.xdt_shortcode_media.id` | Unique numeric identifier for the Instagram media item represented as a string. |
| `data.xdt_shortcode_media.shortcode` | Alphanumeric shortcode extracted from the Instagram post URL. |
| `data.xdt_shortcode_media.comment_count` | Total number of comments left on the post. |
| `data.xdt_shortcode_media.edge_media_preview_like.count` | Total number of likes received by the post. |
| `data.xdt_shortcode_media.created_at` | Publication timestamp in ISO 8601 format. |
| `data.xdt_shortcode_media.display_url` | Direct URL pointing to the primary display image file. |
| `data.xdt_shortcode_media.owner.username` | Instagram username handle of the user who published the post. |
| `data.xdt_shortcode_media.edge_media_to_caption.edges[].node.text` | Raw text content of the caption accompanying the post. |
| `data.xdt_shortcode_media.edge_media_preview_comment.edges[].node.text` | Text content of a preview comment on the post. |

### Notes

- Provide a full post or reel URL in the `url` parameter; you can also set `region` using a 2-letter country code.
- Disable `include_play_count` to avoid an additional fetch when video view statistics are not required.
- To retrieve the complete list of comments beyond the previews, use [scrapecreators/instagram-post-comments](/apis/scrapecreators/instagram-post-comments).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-post.json`](../../../catalog/models/scrapecreators/instagram-post.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-post
