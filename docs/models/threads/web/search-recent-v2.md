# Threads Recent Content Search API (threads/web/search-recent-v2): pricing, parameters and code examples

`threads/web/search-recent-v2` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/threads.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fweb%2Fsearch-recent-v2#inspect)

**Price:** $0.004 per call · **Modes:** sync

Search recent Threads posts grouped into thread structures using keywords or exact phrases. Returns thread items, post text, author profiles, and engagement statistics across optional time windows.

## Pricing

- **$0.004 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-recent-v2#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-recent-v2#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/web/search-recent-v2", "query": "bitcoin"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/web/search-recent-v2', {'query': 'bitcoin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/web/search-recent-v2", {
  "query": "bitcoin"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "threads/web/search-recent-v2", sandbase.Params{
		"query": "bitcoin",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/web/search-recent-v2` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Search query  |
| `end_time` | integer |  | End time in Unix seconds  |
| `end_cursor` | string |  | Pagination cursor  |
| `start_time` | integer |  | Start time in Unix seconds  |
| `exact_match` | boolean |  | Match the exact phrase  |

## Details

This endpoint retrieves recent Threads conversations matching a specified text query. Users can filter results by exact match or restrict the query to a Unix timestamp range. Responses return thread objects containing post text, user profile data, media references, and interaction metrics.

### Use cases

- Track recent brand mentions and customer feedback on Threads.
- Monitor real-time discussions and news around specific keywords or tickers.
- Collect engagement metrics such as likes and replies for market research.
- Archive recent conversations within a targeted date and time range.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/web/search-recent-v2" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "bitcoin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query |
| `end_cursor` | string | No | Pagination cursor |
| `exact_match` | boolean | No | Match the exact phrase |
| `start_time` | integer | No | Start time in Unix seconds |
| `end_time` | integer | No | End time in Unix seconds |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "has_more": false,
  "next_cursor": null,
  "threads": [
    {
      "id": "4061149881333990622",
      "thread_items": [
        {
          "post": {
            "accessibility_caption": null,
            "canonical_url": null,
            "caption": {
              "pk": "18476255710185874",
              "text": "🔸 On-chain tracker Blank: On December 26, a large-scale multichain theft of assets worth over $1.43 million was recorded, affecting the Solana, Ethereum, Bas..."
            },
            "caption_is_edited": false,
            "carousel_media": [],
            "code": "DhcGkzYiETe",
            "detected_language": "en",
            "has_audio": null,
            "id": "4061149881333990622_69819112492",
            "image_versions2": {
              "candidates": []
            },
            "like_count": 0,
            "media_type": 19,
            "original_height": 612,
            "original_width": 612,
            "permalink": "https://www.threads.com/@cryptovka_feed/post/DhcGkzYiETe",
            "pk": "4061149881333990622",
            "product_type": "text_post",
            "taken_at": 1798346821,
            "text_post_app_info": {
              "direct_reply_count": 0,
              "is_reply": false,
              "quote_count": 0,
              "reply_control": "everyone",
              "repost_count": 0,
              "reshare_count": null
            },
            "user": {
              "full_name": "Cryptovka | Feed | Crypto News",
              "id": "69819112492",
              "is_verified": false,
              "pk": "69819112492",
              "profile_pic_url": "https://scontent-ord5-2.cdninstagram.com/v/t51.82787-19/743817478_17936418978320493_7445403258591319081_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=109&_nc_map=ur...",
              "username": "cryptovka_feed"
            },
            "video_versions": null
          }
        }
      ]
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `has_more` | Indicates whether additional pages of search results are available. |
| `next_cursor` | Cursor string to provide in subsequent requests for pagination, or null if no further pages exist. |
| `threads[].id` | Unique identifier for the thread group. |
| `threads[].thread_items[].post.id` | Unique identifier for the post within the thread. |
| `threads[].thread_items[].post.caption.text` | Text content of the post. |
| `threads[].thread_items[].post.taken_at` | Unix timestamp in seconds indicating when the post was shared. |
| `threads[].thread_items[].post.permalink` | Direct URL link to the post on Threads. |
| `threads[].thread_items[].post.user.username` | Username of the account that authored the post. |
| `threads[].thread_items[].post.text_post_app_info.direct_reply_count` | Total number of direct replies received by the post. |

### Notes

- Pagination cursors remain valid for one hour from generation.
- Time filters 'start_time' and 'end_time' accept standard Unix timestamps in seconds, where 'end_time' must equal or exceed 'start_time'.
- Pass 'next_cursor' into 'end_cursor' alongside the original query parameters to fetch subsequent pages until 'has_more' returns false.

### Pricing

$0.004 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/web/search-recent-v2.json`](../../../../catalog/models/threads/web/search-recent-v2.json) · Store page: https://www.sandbase.ai/model/threads/web/search-recent-v2
