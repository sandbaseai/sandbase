# ScrapeCreators Youtube Video Comments API: pricing, parameters and code examples

`scrapecreators/youtube-video-comments` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Fetches comments and replies from a YouTube video, including each comment's text content, author details, like count, reply count, and post date.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/youtube-video-comments", "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/youtube-video-comments', {'url': 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/youtube-video-comments", {
  "url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/youtube-video-comments", sandbase.Params{
	"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/youtube-video-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | YouTube video URL.  |
| `order` | string |  | Order of comments.  |
| `continuationToken` | string |  | Continuation token to get more comments. Get 'continuationToken' from previous response.  |

## Details

This API retrieves comments and replies from a specified YouTube video. It requires a YouTube video URL and supports optional sorting and pagination parameters to traverse through comment threads.

### Use cases

- Analyze viewer sentiment and reactions across top comments on a published video.
- Monitor user questions, feedback, and engagement metrics on product launch videos.
- Export high-engagement discussion threads to identify trending topics or community ideas.
- Track top commenters and verified channel interactions on high-reach video content.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/youtube-video-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | YouTube video URL. |
| `order` | string | No | Order of comments. |
| `continuationToken` | string | No | Continuation token to get more comments. Get 'continuationToken' from previous response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comments": [
    {
      "author": {
        "avatarUrl": "https://yt3.ggpht.com/ytc/AIdro_kcDoQJUNDkDzTrA5kaF5ADVujN-6UcDjMP2Kydtw=s88-c-k-c0x00ffffff-no-rj",
        "channelId": "UCdi6tGxvFvTRGe-7dAn7m7w",
        "channelUrl": "https://youtube.com/@bdr8823",
        "isCreator": false,
        "isVerified": false,
        "name": "@bdr8823"
      },
      "content": "My algebra teacher said that this was a link to the test answers",
      "engagement": {
        "likes": 76000,
        "replies": 772
      },
      "id": "UgwPwTibxdgqCHZxktd4AaABAg",
      "publishedTime": "2019-12-14T15:48:46.034Z",
      "publishedTimeText": "7 years ago",
      "repliesContinuationToken": "Eg0SC2RRdzR3OVdnWGNRGAYygwEaUBIaVWd3UHdUaWJ4ZGdxQ0haeGt0ZDRBYUFCQWciAggAKhhVQ3VBWEZrZ3N3MUw3eGFDZm5kNUpKT3cyC2RRdzR3OVdnWGNRQAFICoIBAggBQi9jb21tZW50LXJlcGxpZ...",
      "replyLevel": 0
    }
  ],
  "continuationToken": "Eg0SC2RRdzR3OVdnWGNRGAYy_gIK1AJnZXRfcmFua2VkX3N0cmVhbXMtLUNxWUJDSUFFRlJlMzBUZ2Ftd0VLbGdFSTJGOFFnQVFZQnlLTEFYdi1ESDRIMWhVd3ZLTVkzamhnNHdhU3BVUVJKUVJwLTNsMDE2U...",
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `comments` | List of comment objects returned for the video. |
| `comments[].id` | The unique identifier string for the YouTube comment. |
| `comments[].content` | The raw text content of the comment. |
| `comments[].author.name` | The display handle or name of the user who posted the comment. |
| `comments[].author.isVerified` | Boolean indicating whether the comment author has a verified YouTube channel badge. |
| `comments[].engagement.likes` | Total count of likes received by the comment. |
| `comments[].engagement.replies` | Total number of replies posted in response to the comment. |
| `comments[].publishedTime` | The ISO 8601 timestamp string representing when the comment was created. |
| `comments[].repliesContinuationToken` | Token used to fetch nested replies for that specific comment thread. |
| `continuationToken` | Token string passed into the next request to paginate the main comment list. |

### Notes

- Paginate through the video's comments by passing the root `continuationToken` back into subsequent requests under the same parameter name.
- Comments can be sorted using the `order` parameter (e.g., set to `top`).
- To extract top-level video metadata and description alongside comments, use [scrapecreators/youtube-video](/apis/scrapecreators/youtube-video).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/youtube-video-comments.json`](../../../catalog/models/scrapecreators/youtube-video-comments.json) · Store page: https://www.sandbase.ai/model/scrapecreators/youtube-video-comments
