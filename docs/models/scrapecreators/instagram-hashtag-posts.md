# ScrapeCreators Instagram Hashtag Posts API: pricing, parameters and code examples

`scrapecreators/instagram-hashtag-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Use this when you know the exact hashtag and want Google-indexed public Instagram posts or reels, optional date filters, and pagination.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/instagram-hashtag-posts", "hashtag": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/instagram-hashtag-posts', {'hashtag': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/instagram-hashtag-posts", {
  "hashtag": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/instagram-hashtag-posts", sandbase.Params{
	"hashtag": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/instagram-hashtag-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | The cursor returned by the previous response. It is the next Google results page number and cannot exceed 11; cursor 12 or greater returns a 400 response.  |
| `hashtag` | string | yes | The hashtag to search for. Include or omit the #.  |
| `media_type` | string |  | Use all to search public posts and reels, or reels to only return reels. Defaults to all.  |
| `date_posted` | string |  | Only return Google-indexed posts found in this relative window.  |

## Details

This API retrieves a list of public, Google-indexed Instagram posts and reels associated with a specific hashtag. It requires a target hashtag and supports optional parameters to filter by publication timeframe, limit media types to reels, or paginate through results.

### Use cases

- Track real-time engagement and view counts for trending campaign hashtags.
- Discover creator content and video reels centered around specific topic tags.
- Analyze top comments and audience reactions on hashtagged community posts.
- Filter and aggregate recent Instagram media posted within specific time windows.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/instagram-hashtag-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"hashtag": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `hashtag` | string | Yes | The hashtag to search for. Include or omit the #. |
| `date_posted` | string | No | Only return Google-indexed posts found in this relative window. |
| `media_type` | string | No | Use all to search public posts and reels, or reels to only return reels. Defaults to all. |
| `cursor` | string | No | The cursor returned by the previous response. It is the next Google results page number and cannot exceed 11; cursor 12 or greater returns a 400 response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cursor": "2",
  "hashtag": "coffee",
  "media_type": "all",
  "posts": [
    {
      "__typename": "XDTGraphVideo",
      "caption": "Coffee ☕️\n\n#coffee #standup #comedian #uklife #caffeine",
      "clips_music_attribution_info": {
        "artist_name": "seannwalsh",
        "audio_id": "29606205142400995",
        "should_mute_audio": false,
        "should_mute_audio_reason": "",
        "song_name": "Original audio",
        "uses_original_audio": true
      },
      "comment_count": 10,
      "comments": [
        {
          "created_at": "2026-11-25T08:41:57.000Z",
          "id": "18117063491599526",
          "like_count": 0,
          "owner": {
            "full_name": "",
            "id": "51810533829",
            "is_verified": false,
            "profile_pic_url": "https://scontent-phl2-1.cdninstagram.com/v/t51.2885-19/275158034_172245528460515_8457047159371191645_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=105&_nc_map=urlge...",
            "username": "damir01420"
          },
          "text": "Your hilarious bro"
        }
      ],
      "display_url": "https://scontent-phl2-1.cdninstagram.com/v/t51.71878-15/907558216_1024528530692375_4805847644706366605_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=110&_nc_map=urlgen_b...",
      "has_audio": true,
      "id": "4033289698346702750",
      "is_ad": false,
      "is_paid_partnership": false,
      "is_video": true,
      "like_count": 493,
      "location": null,
      "owner": {
        "full_name": "Seann Walsh",
        "id": "244683741",
        "is_verified": true,
        "profile_pic_url": "https://scontent-phl2-1.cdninstagram.com/v/t51.75761-19/510443852_18508175611011742_7825495174324287634_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=104&_nc_map=ur...",
        "username": "seannwalsh"
      },
      "product_type": "clips",
      "shortcode": "Df5H5yCMpee",
      "taken_at": "2026-11-18T18:14:28.000Z",
      "thumbnail_src": "https://scontent-phl2-1.cdninstagram.com/v/t51.71878-15/907558216_1024528530692375_4805847644706366605_n.jpg?stp=dst-jpg_e15_tt6&_nc_cat=110&_nc_map=urlgen_b...",
      "url": "https://www.instagram.com/reel/Df5H5yCMpee/",
      "video_duration": 51.686,
      "video_url": "https://scontent-phl2-1.cdninstagram.com/o1/v/t2/f2/m86/AQPftb45IfPIUbft3NKwaxoPkPj0OgP5-RK3MYgveD3qNbaV3YxRnwdmOx08lfzIzknvcXPrw2OgWT5YLbu7KryzFd9OhjyEnckBJ...",
      "video_view_count": 8703
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `cursor` | The pagination token representing the next page number to query in subsequent requests. |
| `posts[].id` | The unique numeric identifier of the Instagram post as a string. |
| `posts[].caption` | The text caption included with the post, containing text, emojis, and hashtags. |
| `posts[].taken_at` | The publication timestamp of the post in ISO 8601 UTC format. |
| `posts[].like_count` | The total number of likes received by the post. |
| `posts[].comment_count` | The total count of comments submitted on the post. |
| `posts[].video_view_count` | The total number of video views, present for video posts and reels. |
| `posts[].owner.username` | The Instagram handle of the account that authored the post. |
| `posts[].comments[].text` | The string content of a comment left on the post. |

### Notes

- The hashtag input parameter accepts values with or without the leading '#' symbol.
- Pagination uses the returned cursor value as the page number, with an upper limit of 11; submitting a cursor of 12 or greater results in an HTTP 400 error.
- Use media_type set to 'reels' to restrict results to video clips, or inspect [Instagram Search Reels](/apis/scrapecreators/instagram-search-reels) for broader reel discovery.
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/instagram-hashtag-posts.json`](../../../catalog/models/scrapecreators/instagram-hashtag-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/instagram-hashtag-posts
