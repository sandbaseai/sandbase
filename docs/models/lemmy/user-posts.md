# Lemmy Posts by User API: pricing, parameters and code examples

`lemmy/user-posts` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fuser-posts#inspect)

**Price:** $0.006 per run in this example (actual price may vary) · **Modes:** sync

List submissions submitted by a specific Lemmy user across federated instances. Accepts a username or profile URL and returns posts with scores, metadata, and pagination tokens.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.006 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.006)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fuser-posts#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fuser-posts#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/user-posts", "username": "tal"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/user-posts', {'username': 'tal'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/user-posts", {
  "username": "tal"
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
	result, err := c.Run(ctx, "lemmy/user-posts", sandbase.Params{
		"username": "tal",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/lemmy/user-posts` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Order: new (default), hot, active (recently commented), top (highest score), most_comments or old.  |
| `instance` | string |  | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read…  |
| `username` | string | yes | A user name such as tal@lemmy.today, or a profile link. Include the @server part when the user is registered on a server other than instance.  |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token.  |

## Details

This endpoint returns posts submitted by a specified Lemmy account, ordered by criteria such as recency, score, or comment activity. It requires a username or profile link, with optional parameters to select the server instance and sorting order. Results include full post details, engagement metrics, community references, and pagination cursors.

### Use cases

- Monitor submission activity and shared links for a specific federated account.
- Display a user's Lemmy posting history directly inside an external portfolio or dashboard.
- Analyze community engagement and score metrics across all submissions from an author.
- Archive historical text, image, and link posts submitted by a target user.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/user-posts" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"username": "tal@lemmy.today"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `username` | string | Yes | A user name such as tal@lemmy.today, or a profile link. Include the @server part when the user is registered on a server other than instance. |
| `instance` | string | No | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read here; their content is also on lemmy.zip. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page is one call; the last page has no next_page_token. |
| `sort` | string | No | Order: new (default), hot, active (recently commented), top (highest score), most_comments or old. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "user_posts",
  "count": 20,
  "next_page_token": "pt1.N-8rwWh_VgPeOYLE4dzkRdKuaAxuoN9asTmL0v0kTLZ_HoQv7vc9XqyDHWqR3M19EQA1Hu1YeLF_mlObRLyhGbPwvI8HYr8mqoVyQTJNJ5fSduD0me2LxN03hLXGbKMZPRbv0aKootybFZQ_agP9Lld_L...",
  "pagination": {
    "has_more": true,
    "page": 1,
    "stop_reason": null
  },
  "platform": "lemmy",
  "results": [
    {
      "author_avatar_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.today%2Fpictrs%2Fimage%2F817e51c0-c1be-4c74-8884-fd73d6631b2b.png",
      "author_id": "3701743",
      "author_name": "tal",
      "author_url": "https://lemmy.today/u/tal",
      "author_username": "tal",
      "body": "![](https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.today%2Fpictrs%2Fimage%2Fe4984e98-d773-49ee-bc9a-c35dfeee0fd6.webp)\n\nhttps://www.loc.gov/pic...",
      "comment_count": 0,
      "community": "politicalcartoons",
      "community_id": "1436975",
      "community_title": "Political Cartoons",
      "downvote_count": 1,
      "id": "77547361",
      "instance": "lemmy.zip",
      "is_featured": false,
      "is_locked": false,
      "is_nsfw": false,
      "origin_url": "https://lemmy.today/post/65546557",
      "platform": "lemmy",
      "posted_at": "2026-12-25T04:37:29+00:00",
      "score": 2,
      "title": "A self-evident fact [Puck, 1897]",
      "upvote_count": 3,
      "url": "https://lemmy.zip/post/77547361"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `next_page_token` | Cursor token used to retrieve the subsequent page of results. |
| `results[].id` | Unique numeric identifier for the post on the queried instance. |
| `results[].title` | Headline or title of the post. |
| `results[].body` | Markdown-formatted body text or content contained in the post. |
| `results[].community` | Short name of the Lemmy community where the post resides. |
| `results[].score` | Net aggregated vote score calculated from upvotes and downvotes. |
| `results[].comment_count` | Total count of comments added to the post. |
| `results[].posted_at` | Timestamp indicating when the submission was originally submitted. |
| `results[].external_url` | Target destination URL if the post links to an external website. |

### Notes

- Include the @server component in username if the account is registered on a different server than instance.
- The default host is lemmy.zip, which carries federated content from lemmy.world and other major Lemmy servers.
- Paginate by supplying next_page_token as the page_token parameter on the subsequent call; the final page omits next_page_token.
- Each call returns 20 posts sorted by default from newest to oldest.

### Pricing

$0.006 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/user-posts.json`](../../../catalog/models/lemmy/user-posts.json) · Store page: https://www.sandbase.ai/model/lemmy/user-posts
