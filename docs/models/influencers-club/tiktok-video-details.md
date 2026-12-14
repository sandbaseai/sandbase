# Influencers.club Tiktok Video Details API: pricing, parameters and code examples

`influencers-club/tiktok-video-details` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.04 per call · **Modes:** sync

Post Details.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.04)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/tiktok-video-details", "url": "https://www.tiktok.com/@khaby.lame/video/7697307919943060767"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/tiktok-video-details', {'url': 'https://www.tiktok.com/@khaby.lame/video/7697307919943060767'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/tiktok-video-details", {
  "url": "https://www.tiktok.com/@khaby.lame/video/7697307919943060767"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/tiktok-video-details", sandbase.Params{
	"url": "https://www.tiktok.com/@khaby.lame/video/7697307919943060767",
})
```

Same call via the path form: `POST /v1/api/influencers-club/tiktok-video-details` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Canonical TikTok video URL, such as https://www.tiktok.com/@khaby.lame/video/7697307919943060767. Short links are unsupported.  |
| `content_type` | string |  | What to return for the video: data (default; video stats, author, caption), comments, transcript, or audio.  |
| `pagination_token` | string |  | pagination token  |

## Details

This API retrieves metadata, engagement statistics, author info, media download links, and optional assets for a specific TikTok video. It requires a canonical TikTok video URL and accepts optional parameters to specify the content type or handle pagination. The response provides the raw upstream video object without automatic follow-up enrichment.

### Use cases

- Track video-level engagement metrics such as play count, digg count, comments, and shares.
- Retrieve direct playback and download URLs for high-definition video files and audio tracks.
- Extract author metadata and audio track details associated with a specific TikTok post.
- Fetch video transcripts or comment threads by supplying the corresponding content_type parameter.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/tiktok-video-details" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.tiktok.com/@khaby.lame/video/7697307919943060767"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Canonical TikTok video URL, such as https://www.tiktok.com/@khaby.lame/video/7697307919943060767. Short links are unsupported. |
| `content_type` | string | No | What to return for the video: data (default; video stats, author, caption), comments, transcript, or audio. |
| `pagination_token` | string | No | pagination token |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "result": {
    "ai_dynamic_cover": "https://p19-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/oUEfaNREQEAfbQWkCqWA5mzHVBFTNq0DlXGY20~tplv-tiktokx-origin.image?dr=8606&refresh_token=v3_0d5...",
    "anchors": null,
    "anchors_extras": "",
    "author": {
      "avatar": "https://p16-common-sign.tiktokcdn-us.com/tos-useast8-avt-0068-tx2/08987e23b94057953fd4f1738694bf5f~tplv-tiktokx-cropcenter-q:300:300:q70.jpeg?dr=8834&refresh...",
      "id": "127905465618821121",
      "nickname": "Khabane lame",
      "unique_id": "khaby.lame"
    },
    "aweme_id": "v15044gf0000db959m7og65qcv5k76pg",
    "collect_count": 43450,
    "comment_count": 16646,
    "commerce_info": {
      "adv_promotable": false,
      "auction_ad_invited": false,
      "branded_content_type": 0,
      "is_diversion_ad": 0,
      "organic_log_extra": "{\"req_id\":\"20261214153036ECC4C5A72133D00674C6\"}",
      "with_comment_filter_words": false
    },
    "commercial_video_info": "",
    "content_desc": [],
    "cover": "https://p19-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/oQbHQmFfa5VY3NlkEGDAQT00RzqAqBOETlEafj~tplv-tiktokx-cropcenter-q:300:400:q70.jpeg?dr=8596&ref...",
    "create_time": 1792169181,
    "digg_count": 884204,
    "download_count": 29370,
    "duration": 9,
    "hd_size": 5280313,
    "hdplay": "https://v16.tokcdn.com/b5af67a23f72096e483aa7e853d0c42f/6ad16900/7697307919943060767_original.mp4",
    "id": "7697307919943060767",
    "is_ad": false,
    "is_nff_or_nr": false,
    "item_comment_settings": 0,
    "mentioned_users": "",
    "music": "https://v16-ies-music.tiktokcdn-us.com/13590ca24e08ba5435c4a3c386504d19/6b29462e/video/tos/useast8/tos-useast8-v-27dcd7-tx2/o0lYCTaBi4zgW3APV1PCJGRIGuUvvti6V...",
    "music_info": {
      "album": "",
      "author": "Khabane lame",
      "cover": "https://p19-common-sign.tiktokcdn-us.com/tos-useast8-avt-0068-tx2/08987e23b94057953fd4f1738694bf5f~tplv-tiktokx-cropcenter-q:1080:1080:q70.jpeg?dr=8837&refre...",
      "create_time": 1792169183,
      "duration": 9,
      "id": "7697308007327730462",
      "original": true,
      "play": "https://v16-ies-music.tiktokcdn-us.com/13590ca24e08ba5435c4a3c386504d19/6b29462e/video/tos/useast8/tos-useast8-v-27dcd7-tx2/o0lYCTaBi4zgW3APV1PCJGRIGuUvvti6V...",
      "title": "original sound - khaby.lame"
    },
    "origin_cover": "https://p16-common-sign.tiktokcdn-us.com/tos-useast8-p-0068-tx2/oYRtUztSmZA4BIFDN9PBaVS1EiAX8iBIbVJ26~tplv-tiktokx-shrink-aq:360:360:q75.webp?dr=11731&refres...",
    "play": "https://v16m.tiktokcdn-us.com/9638f1c18a9f7f94cb3920b2711c9dc2/6b206005/video/tos/useast8/tos-useast8-pve-0068-tx2/okAtBQJDE2EBABOobPVaUIr8ztS8Vii6QRmMZ/?a=1...",
    "play_count": 15308611,
    "region": "US",
    "share_count": 102757,
    "size": 1277330,
    "title": "I guess is time to retire #learnfromkhaby #comedy 🥊",
    "wm_size": 1172783,
    "wmplay": "https://v16m.tiktokcdn-us.com/dcd4d257ac0a3c448f6520bbd9fb7acd/6b206005/video/tos/useast8/tos-useast8-ve-0068c003-tx2/oEexobceKVyjgAIfq0OLnIbGCcEMpRjkmpqAAI/..."
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `result.id` | The unique numerical identifier of the TikTok video as a string. |
| `result.title` | The caption and hashtag text associated with the video post. |
| `result.author.unique_id` | The TikTok handle of the video creator without the leading @ symbol. |
| `result.create_time` | The Unix timestamp in seconds indicating when the video was published. |
| `result.duration` | The length of the video in seconds. |
| `result.play_count` | The total number of times the video has been viewed. |
| `result.digg_count` | The total number of likes received by the video. |
| `result.hdplay` | The direct URL to stream or download the high-definition MP4 video file. |
| `result.music_info.title` | The title of the background audio track or sound attached to the video. |

### Notes

- The url parameter must be a full canonical TikTok video URL; short links are not supported.
- Use content_type to request alternative data such as 'comments', 'transcript', or 'audio' instead of the default 'data' view.
- Pagination is explicit when querying paginated content like comments, requiring the pagination_token from previous responses.
- To discover video URLs across a user's account, query [influencers-club/tiktok-creator-posts](/apis/influencers-club/tiktok-creator-posts).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.04 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/tiktok-video-details.json`](../../../catalog/models/influencers-club/tiktok-video-details.json) · Store page: https://www.sandbase.ai/model/influencers-club/tiktok-video-details
