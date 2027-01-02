# Mastodon User Posts API: pricing, parameters and code examples

`mastodon/user-posts` · data API · Mastodon · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mastodon.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mastodon%2Fuser-posts#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

Retrieve public status changes from a specified Mastodon account. Provide an account handle and an optional instance domain to fetch recent posts.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mastodon%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mastodon/user-posts", "username": "Gargron"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mastodon/user-posts', {'username': 'Gargron'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mastodon/user-posts", {
  "username": "Gargron"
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
	result, err := c.Run(ctx, "mastodon/user-posts", sandbase.Params{
		"username": "Gargron",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mastodon/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `instance` | string |  | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep…  |
| `username` | string | yes | Specifies the Mastodon account handle or full user@instance format, with an optional leading @ symbol. Providing a short handle without specifying an instance defaults to mastodon.social, and identical usernames across…  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns posts from a designated Mastodon account, including text content, engagement counts, and attached media. Provide the account username in standard or user@instance format, along with an optional instance domain. Results support forward pagination using page tokens.

### Use cases

- Archive historical posts from specific Mastodon profiles for local recordkeeping.
- Display an account's recent public feed directly on an external dashboard or website.
- Analyze engagement metrics such as likes, comments, and reblogs across an author's posts.
- Monitor announcements and shared links from public figures across federated instances.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mastodon/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "Gargron@mastodon.social"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | Specifies the Mastodon account handle or full user@instance format, with an optional leading @ symbol. Providing a short handle without specifying an instance defaults to mastodon.social, and identical usernames across different instances represent distinct accounts. |
| `instance` | string | No | Selects a Mastodon instance domain without a scheme or path. Timeline defaults to fosstodon.org and other actions default to mastodon.social. An explicit instance takes precedence over the domain in username, so keep the two values consistent. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 18,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "mastodon",
  "results": [
    {
      "author_name": "Eugen Rochko",
      "author_url": "https://mastodon.social/@Gargron",
      "author_username": "Gargron",
      "comment_count": 10,
      "id": "117842612811907491",
      "instance": "mastodon.social",
      "is_reblog": false,
      "language": "en",
      "like_count": 344,
      "media_urls": [
        "https://files.mastodon.social/media_attachments/files/117/842/609/353/947/227/original/40193e6004ad295d.jpeg"
      ],
      "platform": "mastodon",
      "posted_at": "2026-12-24T18:06:11+00:00",
      "reblog_count": 56,
      "text": "Merry Chrysler! 🎄",
      "url": "https://mastodon.social/@Gargron/117842612811907491"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of posts returned in the current response page. |
| `next_page_token` | Pagination token used to fetch the next set of posts, or null if no further pages exist. |
| `results[].id` | Unique numeric identifier for the status post. |
| `results[].author_username` | Username handle of the account that posted the status. |
| `results[].text` | Full text content of the post. |
| `results[].posted_at` | UTC timestamp indicating when the post was posted in ISO 8601 format. |
| `results[].like_count` | Number of times the post was marked as a favorite. |
| `results[].reblog_count` | Number of times the post was boosted or reblogged. |
| `results[].comment_count` | Number of direct replies to the post. |
| `results[].media_urls[]` | Direct URL linking to an image or media attachment within the post. |

### Notes

- Usernames can be supplied as a simple handle or in user@instance format, with or without a leading @ symbol.
- When the instance is omitted from both the username and instance parameter, requests default to mastodon.social.
- Pass the next_page_token string into the page_token parameter with identical query filters to retrieve the next page.
- Results can be restricted using the limit parameter between 1 and 100 items, with a default of 20.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mastodon/user-posts.json`](../../../catalog/models/mastodon/user-posts.json) · Store page: https://www.sandbase.ai/model/mastodon/user-posts
