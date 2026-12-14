# ScrapeCreators Youtube Community Posts API: pricing, parameters and code examples

`scrapecreators/youtube-community-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches community posts from a YouTube channel's Posts tab, including post ID, URL, content, images, attached video, like count, post time, channel info, and a continuationToken when YouTube has more results.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/youtube-community-posts"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/youtube-community-posts', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/youtube-community-posts", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/youtube-community-posts", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/scrapecreators/youtube-community-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `handle` | string |  | YouTube channel handle.  |
| `channelId` | string |  | YouTube channel ID.  |
| `continuationToken` | string |  | Continuation token to get more community posts. Get 'continuationToken' from previous response.  |

## Details

This API retrieves community posts from a YouTube channel's Posts tab using either a channel handle or channel ID. The response returns an array of post objects containing text content, engagement metrics, timestamps, and attached media, along with a pagination token.

### Use cases

- Monitor text updates and announcements published by specific YouTube creators.
- Track community engagement metrics such as like counts on non-video channel updates.
- Archive images and attached video links shared through channel community feeds.
- Feed channel status updates and community polls into social media tracking dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/youtube-community-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"handle": "nasa"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `channelId` | string | No | YouTube channel ID. |
| `handle` | string | No | YouTube channel handle. |
| `continuationToken` | string | No | Continuation token to get more community posts. Get 'continuationToken' from previous response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "continuationToken": "4qmFsgKTARIYVUNMQV9EaVIxRmZLTnZqdVVwQkhteWxRGl5FZ1Z3YjNOMGM3Z0JBSklEQUtvREtBb2tVVEpvUTFKR1VuSlZhM1JzVTBVMWVWVnFRbGRVYkVWM1pIcFdVRlpzV2tWU1ZVWkNLQXJ5QmdrS0Iwb...",
  "posts": [
    {
      "channel": {
        "handle": "NASA",
        "id": "UCLA_DiR1FfKNvjuUpBHmylQ",
        "title": "NASA",
        "url": "https://www.youtube.com/@NASA"
      },
      "content": "You won't want to miss this. 🤩\n \nAfter a successful launch on Aug. 30, our Nancy Grace Roman Space Telescope is ready to share its first views of our univers...",
      "id": "UgkxUy-2XE2vT9_LNU9ITa0B6KN6SGoQxjIG",
      "image": null,
      "images": [],
      "likeCount": 215,
      "likeCountText": "215",
      "publishedTime": "2026-12-04T21:23:49.324Z",
      "publishedTimeText": "9 days ago",
      "url": "https://www.youtube.com/post/UgkxUy-2XE2vT9_LNU9ITa0B6KN6SGoQxjIG",
      "video": {
        "id": "sdqmf-ZuWJ4",
        "lengthSeconds": 2902,
        "lengthText": "48:22",
        "publishedTime": null,
        "publishedTimeText": "Streamed 6d ago",
        "thumbnail": "https://i.ytimg.com/vi/sdqmf-ZuWJ4/hq720.jpg?sqp=-oaymwEnCNAFEJQDSFryq4qpAxkIARUAAIhCGAHYAQHiAQoIGBACGAY4AUAB&rs=AOn4CLCmdEyFsm3Tflq6q27Womr_deO-1g",
        "title": "First Images from NASA's Nancy Grace Roman Space Telescope (Official NASA Broadcast)",
        "url": "https://www.youtube.com/watch?v=sdqmf-ZuWJ4",
        "viewCountInt": 916192,
        "viewCountText": "916,192 views"
      }
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `continuationToken` | An opaque token string used to request the next page of community posts. |
| `posts[].id` | The unique identifier string of the YouTube community post. |
| `posts[].content` | The full text message published in the community post. |
| `posts[].likeCount` | The total number of likes on the post as an integer. |
| `posts[].publishedTime` | The publication date and time formatted as an ISO 8601 UTC timestamp. |
| `posts[].url` | The direct public web URL pointing to the community post. |
| `posts[].channel.handle` | The YouTube channel handle associated with the author of the post. |
| `posts[].video.id` | The YouTube video ID if a video is embedded or attached to the post, otherwise null. |
| `posts[].video.viewCountInt` | The view count of the attached video as an integer. |
| `success` | A boolean indicating whether the API request was successful. |

### Notes

- Identify the channel using either the `handle` (e.g., 'nasa') or `channelId` parameter.
- Paginate through results by passing the returned `continuationToken` back as a request parameter in subsequent requests.
- When posts do not attach videos or images, fields like `video` and `image` resolve to `null`, and `images` returns an empty array.
- To retrieve individual community post data by post ID, use [scrapecreators/youtube-community-post](/apis/scrapecreators/youtube-community-post), or fetch regular channel uploads using [scrapecreators/youtube-channel-videos](/apis/scrapecreators/youtube-channel-videos).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-community-posts.json`](../../../catalog/models/scrapecreators/youtube-community-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-community-posts
