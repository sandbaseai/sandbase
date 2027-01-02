# Lemmy Community Comments API: pricing, parameters and code examples

`lemmy/comments` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fcomments#inspect)

**Price:** $0.002084–$0.04168 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List comments from posts within a specified Lemmy community. It accepts a community name and optional parameters for instance, sort order, and comment limits.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=10 | 0.002084 |
| limit=200 | 0.04168 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(200.0, Math.max(1.0, (params.limit ?? 10) * 1.0)) / 10.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcomments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fcomments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/comments", "community": "technology"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/comments', {'community': 'technology'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/comments", {
  "community": "technology"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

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
	result, err := c.Run(ctx, "lemmy/comments", sandbase.Params{
		"community": "technology",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sorts posts as hot, active, new, top, most_comments, or new_comments. Search and community default to hot, feed defaults to active, and comments defaults to most_comments.  |
| `limit` | integer |  | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. default `10`; range 1–200 |
| `instance` | string |  | Selects the Lemmy instance domain, such as lemmy.world, which is also the default. A full instance URL is accepted but reduced to its hostname. This chooses the query entry point, not a community name.  |
| `community` | string | yes | Specifies the community name or the cross-instance identifier in name@instance format. In the community action, it lists community posts; in the comments action, it fetches posts from the community and expands their…  |
| `top_range` | string |  | Sets the score window only when sort is top: hour, sixhour, twelvehour, day, week (default), month, threemonths, sixmonths, ninemonths, year, or all. It is not a comment publication-date filter.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |
| `max_comments` | integer |  | Sets the maximum number of comments to fetch per post in the comments action, defaulting to 50 with an allowed range of 1 to 200. It limits comments per post rather than total posts or total comments for the request…  |

## Details

This endpoint extracts comments across posts belonging to a specific Lemmy community. It requires a community identifier and can query directly from different federated instances. Optional settings let you control result ordering, score windows, and comment extraction depth.

### Use cases

- Monitor user discussions and feedback across federated Lemmy groups.
- Analyze community sentiment regarding recent events or technological topics.
- Extract conversational text data for NLP and topic modeling tasks.
- Track upvote trends and engagement metrics on member replies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"community": "technology@lemmy.world"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `community` | string | Yes | Specifies the community name or the cross-instance identifier in name@instance format. In the community action, it lists community posts; in the comments action, it fetches posts from the community and expands their comments rather than querying a single post URL directly. |
| `instance` | string | No | Selects the Lemmy instance domain, such as lemmy.world, which is also the default. A full instance URL is accepted but reduced to its hostname. This chooses the query entry point, not a community name. |
| `max_comments` | integer | No | Sets the maximum number of comments to fetch per post in the comments action, defaulting to 50 with an allowed range of 1 to 200. It limits comments per post rather than total posts or total comments for the request and automatically clamps values outside the allowed range. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `sort` | string | No | Sorts posts as hot, active, new, top, most_comments, or new_comments. Search and community default to hot, feed defaults to active, and comments defaults to most_comments. |
| `top_range` | string | No | Sets the score window only when sort is top: hour, sixhour, twelvehour, day, week (default), month, threemonths, sixmonths, ninemonths, year, or all. It is not a comment publication-date filter. |
| `limit` | integer | No | Rows to return, 1 to 200 (default 10). Billed per block of 10 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "comments",
  "count": 10,
  "next_page_token": "pt1.LmDDaMvjAzhiWUcLwHR_umE6E3eQQuqwGOevsAdg1SGHrGvGMrRHvbeXXPZaZ9oM2rAzhSSHcNTSG4b7Iad810JmyMKHugWdnL0YTl8pRFcbsKMQFox9F54EWL676fjP8ebF9bZPoxU3VWLkg2hxKpmno...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lemmy",
  "results": [
    {
      "author_url": "https://lemmy.cafe/u/baines",
      "author_username": "baines",
      "community": "technology",
      "depth": 1,
      "downvote_count": 0,
      "id": 27609291,
      "is_deleted": false,
      "platform": "lemmy",
      "post_title": "Rule Change to Counter AI Responses",
      "post_url": "https://lemmy.world/post/56243146",
      "posted_at": "2026-12-26T22:19:36.690065+00:00",
      "score": 42,
      "text": "get em boys!",
      "upvote_count": 42
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique numeric identifier of the comment. |
| `results[].author_username` | The username of the account that posted the comment. |
| `results[].author_url` | The web link to the author profile page. |
| `results[].community` | The name of the community where the parent post resides. |
| `results[].post_title` | The title of the post containing the comment. |
| `results[].post_url` | The web link to the parent post. |
| `results[].posted_at` | The ISO 8601 timestamp indicating when the comment was submitted. |
| `results[].score` | The net score of the comment after subtracting downvotes from upvotes. |
| `results[].text` | The raw text content of the comment. |
| `results[].depth` | The reply level of the comment within the conversation thread. |

### Notes

- The community parameter accepts either a standard name or a federated name@instance identifier.
- Pagination uses next_page_token, which remains valid for 24 hours from generation.
- The max_comments parameter restricts how many comments are pulled per post between 1 and 200, defaulting to 50.
- The limit parameter determines total rows returned per page, ranging from 1 to 200 with a default of 10.

### Pricing

$0.002084 per block of 10 rows: the default 10 rows cost $0.002084, up to 200 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/comments.json`](../../../catalog/models/lemmy/comments.json) · Store page: https://www.sandbase.ai/model/lemmy/comments
