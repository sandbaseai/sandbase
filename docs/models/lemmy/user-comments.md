# Lemmy User Comments API: pricing, parameters and code examples

`lemmy/user-comments` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fuser-comments#inspect)

**Price:** $0.004188 per run in this example (actual price may vary) · **Modes:** sync

List comments submitted by a specified Lemmy user across federated communities. Takes a username with its server or a profile link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.004188 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.004188)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fuser-comments#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fuser-comments#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/user-comments", "username": "throws_lemy"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/user-comments', {'username': 'throws_lemy'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/user-comments", {
  "username": "throws_lemy"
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
	result, err := c.Run(ctx, "lemmy/user-comments", sandbase.Params{
		"username": "throws_lemy",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/user-comments` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: new (default), top, hot, old or controversial.  |
| `instance` | string |  | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too.  |
| `username` | string | yes | User name with its server, such as throws_lemy@lemmy.nz, or the profile link.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no…  |

## Details

This endpoint returns comments authored by a specific Lemmy account, including comment text, target post titles, community identifiers, and vote metrics. It requires a username formatted with its instance domain or a full profile URL. Results can be filtered by sort order and navigated using page tokens.

### Use cases

- Track discussion history and community involvement for an individual account.
- Monitor user sentiment and conversational feedback across federated forums.
- Review historical user contributions for community moderation purposes.
- Export top-rated user responses for cross-platform community research.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/user-comments" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "throws_lemy@lemmy.nz"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | User name with its server, such as throws_lemy@lemmy.nz, or the profile link. |
| `instance` | string | No | Lemmy server that answers, lemmy.zip by default. Some servers, lemmy.world among them, do not allow this; their content is on lemmy.zip too. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call, and the last page has no next_page_token. |
| `sort` | string | No | Order: new (default), top, hot, old or controversial. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_comments",
  "count": 20,
  "next_page_token": "pt1.McghQNurnnlPJLzWncJSugg-Rgs3qUAja2jocQxGtJODA9E8TOsyGfQ2CU9SLE9rjZNd1v2zZC0XN73aSGub-j6EK647YAokp2BdE2t8pWOZqXNxS3OZtckekfXVbiS-P4WjNR9k35MBBE2ef7DsKKKxY...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lemmy",
  "results": [
    {
      "author_avatar_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.nz%2Fpictrs%2Fimage%2F5fbdb28d-1811-4bb3-a4f7-64533798157e.jpeg",
      "author_id": "367334",
      "author_name": "Lee Duna",
      "author_url": "https://lemmy.nz/u/throws_lemy",
      "author_username": "throws_lemy",
      "community": "fuck_ai",
      "depth": 3,
      "downvote_count": 0,
      "id": "31112418",
      "instance": "lemmy.zip",
      "origin_url": "https://lemmy.nz/comment/25572436",
      "parent_comment_id": "31108386",
      "platform": "lemmy",
      "post_id": "77344998",
      "post_title": "You made it all by yourself, did you?",
      "posted_at": "2026-12-22T14:04:58+00:00",
      "reply_count": 0,
      "score": 6,
      "text": "I had no idea that Noctalia came from a simple bar. It's a shame they turned to vibe coding.",
      "upvote_count": 6,
      "url": "https://lemmy.zip/comment/31112418"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].id` | The unique identifier for the comment. |
| `results[].text` | The textual body of the comment. |
| `results[].post_title` | The title of the post containing the comment. |
| `results[].community` | The name of the community where the discussion takes place. |
| `results[].score` | The net score of the comment based on upvotes minus downvotes. |
| `results[].posted_at` | The timestamp when the comment was submitted, formatted in ISO 8601. |
| `results[].author_username` | The username of the comment author. |
| `next_page_token` | A token passed into subsequent queries to fetch the next set of results. |

### Notes

- Supply the username in the format user@server or provide a complete user profile URL.
- Each call retrieves up to 20 comments per page.
- To access the next page, pass the exact next_page_token value into the page_token parameter with identical query parameters.
- Valid sort options are new, top, hot, old, and controversial, with new being the default.

### Pricing

$0.004188 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/user-comments.json`](../../../catalog/models/lemmy/user-comments.json) · Store page: https://www.sandbase.ai/model/lemmy/user-comments
