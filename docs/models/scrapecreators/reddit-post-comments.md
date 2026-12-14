# ScrapeCreators Reddit Post Comments API: pricing, parameters and code examples

`scrapecreators/reddit-post-comments` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Retrieves comments and post details from a Reddit post by URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/reddit-post-comments", "url": "https://www.reddit.com/r/coffee/comments/1wi3emx"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/reddit-post-comments', {'url': 'https://www.reddit.com/r/coffee/comments/1wi3emx'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/reddit-post-comments", {
  "url": "https://www.reddit.com/r/coffee/comments/1wi3emx"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/reddit-post-comments", sandbase.Params{
	"url": "https://www.reddit.com/r/coffee/comments/1wi3emx",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/reddit-post-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Reddit post URL.  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `cursor` | string |  | One opaque cursor returned by the previous response to get more comments or replies. Do not combine multiple cursors.  |

## Details

This endpoint retrieves top-level comments, nested replies, and post metadata from a specific Reddit submission. It requires a Reddit post URL, with optional parameters to pass pagination cursors or return a trimmed response.

### Use cases

- Extract consumer sentiment and opinions from product discussion threads.
- Archive comment trees and nested discussions for natural language processing datasets.
- Monitor user feedback and community responses on brand-related Reddit threads.
- Audit upvote scores and engagement metrics across comments on a post.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/reddit-post-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.reddit.com/r/coffee/comments/1wi3emx"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Reddit post URL. |
| `cursor` | string | No | One opaque cursor returned by the previous response to get more comments or replies. Do not combine multiple cursors. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "comments": [
    {
      "author": "BigDraw_",
      "author_fullname": null,
      "body": "Black coffee: “Nescafe Gold Smooth and Rich” or “Davidoff Rich Aroma”\n\n With milk: “Davidoff Crema Intense”",
      "body_html": "\n      <p>\n      Black coffee: “Nescafe Gold Smooth and Rich” or “Davidoff Rich Aroma”\n    </p><p>\n      With milk: “Davidoff Crema Intense”\n    </p>\n    ",
      "collapsed": false,
      "created_at_iso": "2026-09-16T17:21:24.000Z",
      "created_utc": 1789579284,
      "distinguished": null,
      "downs": 0,
      "id": "pa79t95",
      "is_submitter": false,
      "name": "t1_pa79t95",
      "parent_id": "t3_1wi3emx",
      "permalink": "/r/coffeeindia/comments/1wi3emx/comment/pa79t95/",
      "replies": {
        "items": [
          {
            "author": "hephaestus29",
            "author_fullname": null,
            "body": "Davidoff Rich Aroma with milk tastes divine.",
            "body_html": "\n      <p>\n      Davidoff Rich Aroma with milk tastes divine.\n    </p>\n    ",
            "collapsed": false,
            "created_at_iso": "2026-09-16T18:39:41.000Z",
            "created_utc": 1789583981,
            "distinguished": null,
            "downs": 0,
            "id": "pa7syou",
            "is_submitter": false,
            "name": "t1_pa7syou",
            "parent_id": "t1_pa79t95",
            "permalink": "/r/coffeeindia/comments/1wi3emx/comment/pa7syou/",
            "replies": {
              "items": [],
              "more": {
                "cursor": "eyJ0eXBlIjoic2hyZWRkaXRfbW9yZV9jb21tZW50cyIsInNyYyI6Ii9zdmMvc2hyZWRkaXQvbW9yZS1jb21tZW50cy9jb2ZmZWVpbmRpYS90M18xd2kzZW14P3NvcnQ9Q09ORklERU5DRSZzdGFydGluZ0RlcHRoPTImY29tbWVudFBhcmVudFBvc2l0aW9ucz0wLDAiLCJjdXJzb3IiOiJZMjl0YldWdWRIUnlaV1U2Tm1ZeVl6Z3dOak1zT2pveU9tUXhPblF4WDNCaE4zTjViM1U9Iiwic3VicmVkZGl0IjoiY29mZmVlIiwicG9zdElkIjoiMXdpM2VteCIsInBhcmVudFRoaW5nSWQiOiJ0MV9wYTdzeW91In0",
                "has_more": true
              }
            },
            "score": 10,
            "stickied": false,
            "ups": 10,
            "url": "https://www.reddit.com/r/coffeeindia/comments/1wi3emx/comment/pa7syou/"
          }
        ],
        "more": {
          "cursor": "eyJ0eXBlIjoic2hyZWRkaXRfbW9yZV9jb21tZW50cyIsInNyYyI6Ii9zdmMvc2hyZWRkaXQvbW9yZS1jb21tZW50cy9jb2ZmZWVpbmRpYS90M18xd2kzZW14P3NvcnQ9Q09ORklERU5DRSZzdGFydGluZ0Rlc...",
          "has_more": true
        }
      },
      "score": 35,
      "stickied": false,
      "ups": 35,
      "url": "https://www.reddit.com/r/coffeeindia/comments/1wi3emx/comment/pa79t95/"
    }
  ],
  "more": {
    "cursor": "eyJ0eXBlIjoic2hyZWRkaXRfbW9yZV9jb21tZW50cyIsInNyYyI6Ii9zdmMvc2hyZWRkaXQvbW9yZS1jb21tZW50cy9jb2ZmZWUvdDNfMXdpM2VteD9zZWVrZXItc2Vzc2lvbj1mYWxzZSZyZW5kZXItbW9kZ...",
    "has_more": true
  },
  "post": {
    "archived": false,
    "author": null,
    "author_fullname": null,
    "created": null,
    "created_at_iso": null,
    "created_utc": null,
    "downs": 0,
    "gallery_data": {
      "items": [
        {
          "media_id": "best-coffee-suggestions-please-v0-uc97efep0xph1"
        }
      ]
    },
    "id": "1wi3emx",
    "is_gallery": true,
    "is_video": false,
    "locked": false,
    "media_metadata": {
      "best-coffee-suggestions-please-v0-s83lceep0xph1": {
        "e": "Image",
        "id": "best-coffee-suggestions-please-v0-s83lceep0xph1",
        "m": "image/jpeg",
        "p": [],
        "s": {
          "u": "https://preview.redd.it/best-coffee-suggestions-please-v0-s83lceep0xph1.jpg?width=640&crop=smart&auto=webp&s=b849075c881e778f9ffc1a0e52db034810097690",
          "x": null,
          "y": null
        },
        "status": "valid"
      },
      "best-coffee-suggestions-please-v0-uc97efep0xph1": {
        "e": "Image",
        "id": "best-coffee-suggestions-please-v0-uc97efep0xph1",
        "m": "image/jpeg",
        "p": [],
        "s": {
          "u": "https://preview.redd.it/best-coffee-suggestions-please-v0-uc97efep0xph1.jpg?width=640&crop=smart&auto=webp&s=7031247137c01491ce65c7e5731e3649ab857548",
          "x": null,
          "y": null
        },
        "status": "valid"
      }
    },
    "name": "t3_1wi3emx",
    "num_comments": 0,
    "over_18": false,
    "permalink": "/r/coffeeindia/comments/1wi3emx/best_coffee_suggestions_please/",
    "post_hint": "image",
    "preview": {
      "enabled": true,
      "images": [
        {
          "id": "best-coffee-suggestions-please-v0-uc97efep0xph1",
          "resolutions": [],
          "source": {
            "height": null,
            "url": "https://preview.redd.it/best-coffee-suggestions-please-v0-uc97efep0xph1.jpg?width=640&crop=smart&auto=webp&s=7031247137c01491ce65c7e5731e3649ab857548",
            "width": null
          },
          "variants": {}
        }
      ]
    },
    "score": 0,
    "selftext": null,
    "selftext_html": null,
    "spoiler": false,
    "subreddit": "coffee",
    "subreddit_subscribers": null,
    "title": "Best coffee suggestions. Please",
    "total_awards_received": 0,
    "ups": 0,
    "upvote_ratio": null,
    "url": "https://www.reddit.com/r/coffeeindia/comments/1wi3emx/best_coffee_suggestions_please/"
  },
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `comments[].id` | The unique alphanumeric identifier of the comment. |
| `comments[].body` | The plain text body content of the comment. |
| `comments[].created_at_iso` | The timestamp when the comment was posted, formatted as an ISO 8601 UTC string. |
| `comments[].score` | The net upvote score of the comment. |
| `comments[].replies.items[]` | A list of child comment objects representing direct replies. |
| `more.cursor` | An opaque pagination token used to fetch the next set of top-level comments. |
| `more.has_more` | A boolean indicating whether additional comments are available for the post. |
| `post.id` | The unique alphanumeric identifier of the Reddit post. |
| `post.title` | The submission title of the post. |

### Notes

- Requests require a valid Reddit post URL supplied to the url parameter.
- Pagination is handled by passing the opaque string from more.cursor (or a reply thread's more.cursor) into the cursor request field; cursors must be requested individually and not combined.
- Setting trim to true returns a reduced set of fields in the response payload.
- To locate post URLs across communities, query [scrapecreators/reddit-search-posts](/apis/scrapecreators/reddit-search-posts) or [scrapecreators/reddit-subreddit-posts](/apis/scrapecreators/reddit-subreddit-posts).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/reddit-post-comments.json`](../../../catalog/models/scrapecreators/reddit-post-comments.json) · Store page: https://www.sandbase.ai/model/scrapecreators/reddit-post-comments
