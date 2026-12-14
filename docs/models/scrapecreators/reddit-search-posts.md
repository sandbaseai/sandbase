# ScrapeCreators Reddit Search Posts API: pricing, parameters and code examples

`scrapecreators/reddit-search-posts` · data API · ScrapeCreators · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Searches across all of Reddit for posts or comments matching a query.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "scrapecreators/reddit-search-posts", "query": "coffee"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('scrapecreators/reddit-search-posts', {'query': 'coffee'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("scrapecreators/reddit-search-posts", {
  "query": "coffee"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "scrapecreators/reddit-search-posts", sandbase.Params{
	"query": "coffee",
})
```

Same call via the path form: `POST /v1/api/scrapecreators/reddit-search-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Prefer relevance when you want posts matching the query. One of: relevance \| new \| top \| comment_count. sort=new is chronological newest-first and often returns weakly related or unrelated sitewide posts (not "recent…  |
| `trim` | boolean |  | Set to true for a trimmed down version of the response.  |
| `after` | string |  | Pagination token from the previous response (after) to get the next page.  |
| `query` | string | yes | Search query.  |
| `filter` | string |  | Search posts or comments. Default posts.  |
| `timeframe` | string |  | Post search timeframe. One of: all \| day \| week \| month \| year.  |

## Details

This API searches Reddit globally for posts or comments matching a text query. It takes a search string along with optional filters for target content type, sorting order, timeframe, and pagination tokens, returning a list of matching Reddit submissions alongside pagination metadata.

### Use cases

- Track sitewide brand mentions and product feedback across multiple subreddits.
- Monitor consumer sentiment and discussions regarding trending industry topics.
- Discover high-engagement community threads based on specific keywords.
- Identify active communities and subreddits discussing a specialized niche.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/scrapecreators/reddit-search-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "coffee"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query. |
| `sort` | string | No | Prefer relevance when you want posts matching the query. One of: relevance / new / top / comment_count. sort=new is chronological newest-first and often returns weakly related or unrelated sitewide posts (not "recent posts about X"). Brand/token queries may also match colloquial substrings under new. Comment search supports relevance, new, and top; comment_count is for post search only. |
| `filter` | string | No | Search posts or comments. Default posts. |
| `timeframe` | string | No | Post search timeframe. One of: all / day / week / month / year. |
| `after` | string | No | Pagination token from the previous response (after) to get the next page. |
| `trim` | boolean | No | Set to true for a trimmed down version of the response. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "after": "eyJ0eXBlIjoicmVkZGl0X2d1ZXN0X3NlYXJjaCIsImZpbHRlciI6InBvc3RzIiwiY3Vyc29yIjoiTWpRPSIsIm9mZnNldCI6MjV9",
  "posts": [
    {
      "author": "Serious_Koala_3714",
      "author_fullname": "t2_h5s6diss",
      "created": 1789578848,
      "created_at_iso": "2026-09-16T17:14:08.000Z",
      "created_utc": 1789578848,
      "downs": 0,
      "gallery_data": {
        "items": [
          {
            "media_id": "uc97efep0xph1"
          }
        ]
      },
      "id": "1wi3emx",
      "is_gallery": true,
      "is_video": false,
      "media_metadata": {
        "s83lceep0xph1": {
          "e": "Image",
          "id": "s83lceep0xph1",
          "m": "image/jpg",
          "p": [
            {
              "u": "https://preview.redd.it/s83lceep0xph1.jpg?width=108&auto=webp&s=9ba46405cf39739c3c755d9a138f05284db5d157",
              "x": 108,
              "y": 192
            }
          ],
          "s": {
            "u": "https://i.redd.it/s83lceep0xph1.jpg",
            "x": 4536,
            "y": 8064
          },
          "status": "valid"
        },
        "uc97efep0xph1": {
          "e": "Image",
          "id": "uc97efep0xph1",
          "m": "image/jpg",
          "p": [
            {
              "u": "https://preview.redd.it/uc97efep0xph1.jpg?width=108&auto=webp&s=a551d46dce565349ce37ab8ba19de27c3aca70bb",
              "x": 108,
              "y": 192
            }
          ],
          "s": {
            "u": "https://i.redd.it/uc97efep0xph1.jpg",
            "x": 4536,
            "y": 8064
          },
          "status": "valid"
        }
      },
      "name": "t3_1wi3emx",
      "num_comments": 425,
      "over_18": false,
      "permalink": "/r/coffeeindia/comments/1wi3emx/best_coffee_suggestions_please/",
      "position": 0,
      "post_id": "t3_1wi3emx",
      "preview": {
        "enabled": true,
        "images": [
          {
            "id": "uc97efep0xph1",
            "resolutions": [
              {
                "height": 192,
                "url": "https://preview.redd.it/uc97efep0xph1.jpg?width=108&auto=webp&s=a551d46dce565349ce37ab8ba19de27c3aca70bb",
                "width": 108
              }
            ],
            "source": {
              "height": 8064,
              "url": "https://i.redd.it/uc97efep0xph1.jpg",
              "width": 4536
            },
            "variants": {}
          }
        ]
      },
      "relative_position": 0,
      "score": 802,
      "selftext": null,
      "selftext_html": null,
      "spoiler": false,
      "subreddit": "coffeeindia",
      "subreddit_subscribers": 25971,
      "thumbnail": "https://preview.redd.it/uc97efep0xph1.jpg?width=140&height=140&crop=1%3A1%2Csmart&auto=webp&s=1f72b48027aebda1732f73aeeff2a29cf64b6ca4",
      "thumbnail_blurred": false,
      "title": "Best coffee suggestions. Please",
      "total_awards_received": null,
      "ups": 802,
      "upvote_ratio": null,
      "url": "https://www.reddit.com/r/coffeeindia/comments/1wi3emx/best_coffee_suggestions_please/",
      "url_overridden_by_dest": "https://www.reddit.com/gallery/1wi3emx"
    }
  ],
  "success": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `after` | An opaque pagination cursor string to pass into subsequent requests to retrieve the next page of results. |
| `success` | A boolean indicating whether the search request completed successfully. |
| `posts[].id` | The unique base-36 Reddit post identifier string. |
| `posts[].title` | The text title of the Reddit post. |
| `posts[].author` | The Reddit username of the account that created the post. |
| `posts[].subreddit` | The display name of the subreddit where the submission was published. |
| `posts[].score` | The net number of upvotes the post has received. |
| `posts[].num_comments` | The total integer count of comments posted on the thread. |
| `posts[].created_at_iso` | The UTC creation timestamp of the post formatted as an ISO 8601 string. |
| `posts[].selftext` | The raw markdown body text of text-based submissions, or null for link and media posts. |

### Notes

- Pagination is handled via cursor tokens: pass the value of the returned 'after' field into the 'after' request parameter on the next call.
- Sorting by 'new' applies strict chronological ordering across the entire platform, which may yield weakly related matches compared to 'relevance'.
- Set 'filter' to 'comments' to search individual comments instead of posts, though 'comment_count' sorting is only valid for post searches.
- To fetch individual comment threads from search results, use the [scrapecreators/reddit-post-comments](/apis/scrapecreators/reddit-post-comments) endpoint, or retrieve subreddit feeds directly with [scrapecreators/reddit-subreddit-posts](/apis/scrapecreators/reddit-subreddit-posts).
- Data comes from ScrapeCreators and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/scrapecreators/reddit-search-posts.json`](../../../catalog/models/scrapecreators/reddit-search-posts.json) · Store page: https://www.sandbase.ai/model/scrapecreators/reddit-search-posts
