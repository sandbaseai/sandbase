# ScrapeCreators Facebook Post API: pricing, parameters and code examples

`scrapecreators/facebook-post` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Retrieves a single public Facebook post or reel by URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/facebook-post", "url": "https://www.facebook.com/zuck/posts/10102577175875681"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/facebook-post', {'url': 'https://www.facebook.com/zuck/posts/10102577175875681'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/facebook-post", {
  "url": "https://www.facebook.com/zuck/posts/10102577175875681"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/facebook-post", sandbase.Params{
	"url": "https://www.facebook.com/zuck/posts/10102577175875681",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/facebook-post` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | The URL of the post to get.  |
| `cache_max_age` | string |  | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the…  |

## Details

This API retrieves details and engagement metrics for a single public Facebook post or reel using its URL. It returns post metadata including text content, author details, interaction counts, media URLs, and top comments. An optional cache parameter can be configured to return cached data.

### Use cases

- Extract the text, timestamp, and author details of a specific Facebook post.
- Monitor engagement statistics such as reactions, share counts, and comment volume.
- Retrieve embedded media assets like images or video playback URLs from a post.
- Inspect top-level public comments and reaction breakdowns on individual comments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/facebook-post" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.facebook.com/zuck/posts/10102577175875681"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | The URL of the post to get. |
| `cache_max_age` | string | No | If we have a response in the cache that is this many days old or newer, return the cached response (0 credits, with "cached": true and a "cached_at" timestamp). Otherwise, scrape a live result (1 credit). See the Caching page for details. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "author": {
    "handle": "zuck",
    "id": "4",
    "image": "https://scontent-lga3-2.xx.fbcdn.net/v/t39.30808-1/824997889_10117988912521901_6461829225333448476_n.jpg?stp=c365.27.1364.1364a_dst-jpg_tt6&cstp=mx1364x1364&...",
    "is_verified": null,
    "name": "Mark Zuckerberg",
    "url": "https://www.facebook.com/zuck"
  },
  "comment_count": 30286,
  "comments": [
    {
      "author": {
        "__isActor": "User",
        "__isEntity": "User",
        "__typename": "User",
        "gender": "MALE",
        "id": "100000776349578",
        "name": "Rockman Gibbs",
        "profile_picture": "https://scontent-lga3-1.xx.fbcdn.net/v/t39.30808-1/314736958_5594862160549607_6813966805720100594_n.jpg?stp=c828.0.1088.1088a_cp0_dst-jpg_tt6&cstp=mx1088x108...",
        "profile_picture_depth_0": {
          "uri": "https://scontent-lga3-1.xx.fbcdn.net/v/t39.30808-1/314736958_5594862160549607_6813966805720100594_n.jpg?stp=c828.0.1088.1088a_cp0_dst-jpg_tt6&cstp=mx1088x108..."
        },
        "profile_picture_depth_0_increased": {
          "uri": "https://scontent-lga3-1.xx.fbcdn.net/v/t39.30808-1/314736958_5594862160549607_6813966805720100594_n.jpg?stp=c828.0.1088.1088a_cp0_dst-jpg_tt6&cstp=mx1088x108..."
        },
        "profile_picture_depth_1": {
          "uri": "https://scontent-lga3-1.xx.fbcdn.net/v/t39.30808-1/314736958_5594862160549607_6813966805720100594_n.jpg?stp=c828.0.1088.1088a_cp0_dst-jpg_tt6&cstp=mx1088x108..."
        },
        "url": "https://www.facebook.com/JubeiOni",
        "work_info": null
      },
      "id": "Y29tbWVudDoxMDEwMjU3NzE3NTg3NTY4MV8xMDEwMjU3NzE4MTkwMzYwMQ==",
      "reaction_count": 24,
      "reactions": {
        "anger": 0,
        "care": 0,
        "confused": 0,
        "haha": 0,
        "like": 24,
        "love": 0,
        "pride": 0,
        "sad": 0,
        "thankful": 0,
        "wow": 0
      },
      "text": "Make your own videogame Mark"
    }
  ],
  "creation_time": "2016-01-03T22:46:34.000Z",
  "description": "Every year, I take on a personal challenge to learn new things and grow outside my work at Facebook. My challenges in recent years have been to read two book...",
  "feedback_id": "ZmVlZGJhY2s6cGZiaWQwMlNrVGgzN0FpcVVwVm5EUXNHaE1xcDFzTHhlQjFwdzVmemZLSHJUTDh6UzR0dmtZMXQzQmE0dUZLeTJwRUc0VU1s",
  "image_url": null,
  "images": [],
  "is_paid_partnership": null,
  "like_count": 550,
  "link_attachment": null,
  "post_id": "10102577175875681",
  "reaction_counts": {
    "anger": 0,
    "care": 1,
    "confused": 0,
    "haha": 0,
    "like": 517,
    "love": 29,
    "pride": 0,
    "sad": 0,
    "thankful": 0,
    "wow": 3
  },
  "share_count": 19190,
  "shared_post_id": null,
  "shared_post_url": null,
  "success": true,
  "thumbnail": null,
  "url": "https://www.facebook.com/zuck/posts/10102577175875681",
  "video": {
    "captions_url": null,
    "hd_url": null,
    "height": null,
    "id": null,
    "length_in_second": null,
    "sd_url": null,
    "thumbnail": null,
    "width": null
  },
  "videos": [],
  "view_count": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `post_id` | The unique numerical identifier of the Facebook post as a string. |
| `author.name` | The display name of the user or page that published the post. |
| `creation_time` | The ISO 8601 UTC timestamp indicating when the post was created. |
| `description` | The primary text body or caption associated with the post. |
| `reaction_counts` | An object detailing counts for each reaction type, such as like, love, care, and wow. |
| `share_count` | The total number of times the post has been shared. |
| `comment_count` | The total number of comments left on the post. |
| `comments[].id` | The base64-encoded identifier for an individual comment. |
| `comments[].text` | The raw text content of the comment. |
| `video.sd_url` | Direct URL to the standard definition video file if the post contains video media. |

### Notes

- The request requires a valid public Facebook URL passed in the `url` field.
- The `cache_max_age` parameter accepts duration strings (such as `1d`) to serve cached results when available.
- Only a sample of top comments is returned in the response; use [scrapecreators/facebook-post-comments](/apis/scrapecreators/facebook-post-comments) to paginate through the full list of comments.
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/facebook-post.json`](../../../catalog/models/scrapecreators/facebook-post.json) · Store page: https://www.sandbase.ai/model/scrapecreators/facebook-post
