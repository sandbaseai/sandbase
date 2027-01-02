# Lemmy User Profile API: pricing, parameters and code examples

`lemmy/profile` · data API · Lemmy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/lemmy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=lemmy%2Fprofile#inspect)

**Price:** $0.001 per run in this example (actual price may vary) · **Modes:** sync

Look up account metadata for a Lemmy user, including bio, activity counts, and recent posts and comments. Requires a username or profile link, with an optional instance domain.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.001 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fprofile#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=lemmy%2Fprofile#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lemmy/profile", "username": "tal"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('lemmy/profile', {'username': 'tal'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("lemmy/profile", {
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
	result, err := c.Run(ctx, "lemmy/profile", sandbase.Params{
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

Same call via the path form: `POST /v1/api/lemmy/profile` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `instance` | string |  | A Lemmy server's domain: lemmy.zip (default), or another such as feddit.uk or sopuli.xyz. lemmy.world, lemmy.ml, sh.itjust.works, feddit.org, lemmy.ca, lemmy.dbzer0.com, programming.dev and aussie.zone are not read…  |
| `username` | string | yes | A user name such as tal@lemmy.today, or a profile link. Include the @server part when the user is registered on a server other than instance.  |

## Details

This API retrieves user profile data across the Lemmy federation, including administrative flags, account age, and aggregate contribution counts. Each response also includes up to five recent posts and comments submitted by the user. Requests require a username or profile URL, and an optional instance parameter that defaults to lemmy.zip.

### Use cases

- Verify account authenticity by checking account age, ban status, and bot flags.
- Display user metadata such as avatars, bios, and total comment tallies in community dashboards.
- Review an author's recent contributions and community participation across the network.
- Track engagement metrics by evaluating recent post scores and reply counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/lemmy/profile" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "profile",
  "platform": "lemmy",
  "results": {
    "avatar_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.today%2Fpictrs%2Fimage%2F817e51c0-c1be-4c74-8884-fd73d6631b2b.png",
    "bio": "Off-and-on trying out an account over at @tal@oleo.cafe due to scraping bots bogging down lemmy.today to the point of near-unusability.",
    "comment_count": 14157,
    "created_at": "2023-10-04T15:20:28+00:00",
    "display_name": "tal",
    "id": "3701743",
    "instance": "lemmy.zip",
    "is_admin": false,
    "is_banned": false,
    "is_bot": false,
    "is_local": false,
    "platform": "lemmy",
    "post_count": 683,
    "recent_comments": [
      {
        "author_avatar_url": "https://lemmy.zip/api/v3/image_proxy?url=https%3A%2F%2Flemmy.today%2Fpictrs%2Fimage%2F817e51c0-c1be-4c74-8884-fd73d6631b2b.png",
        "author_id": "3701743",
        "author_name": "tal",
        "author_url": "https://lemmy.today/u/tal",
        "author_username": "tal",
        "community": "technology",
        "depth": 2,
        "downvote_count": 0,
        "id": "31177932",
        "instance": "lemmy.zip",
        "origin_url": "https://lemmy.today/comment/28943776",
        "parent_comment_id": "31175993",
        "platform": "lemmy",
        "post_id": "77584541",
        "post_title": "CD and DVD sales soar as buyers get ‘fed up’ with streaming",
        "posted_at": "2026-12-25T21:48:14+00:00",
        "reply_count": 1,
        "score": 10,
        "text": "I'm getting 4k/UHD Blu-Rays after having rarely purchased video discs because streamed video often has lower bitrates, because I can keep the recording, and ...",
        "updated_at": "2026-12-25T23:00:50+00:00",
        "upvote_count": 10,
        "url": "https://lemmy.zip/comment/31177932"
      }
    ],
    "recent_posts": [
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
    ],
    "url": "https://lemmy.today/u/tal",
    "username": "tal"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results.id` | Unique numeric identifier for the user account on the target instance. |
| `results.username` | Username handle of the account. |
| `results.bio` | User-provided profile biography text. |
| `results.post_count` | Total number of posts submitted by the account. |
| `results.comment_count` | Total number of comments submitted by the account. |
| `results.is_bot` | Indicates whether the account is designated as an automated bot. |
| `results.recent_comments[].text` | Body text of a comment submitted by the user. |
| `results.recent_posts[].title` | Title of a post submitted by the user. |
| `results.recent_posts[].score` | Net voting score calculated from upvotes and downvotes on the post. |

### Notes

- Include the server domain in the username (such as user@domain) when querying accounts registered outside the target instance.
- The instance parameter defaults to lemmy.zip, but accepts other domains such as feddit.uk or sopuli.xyz.
- Internal ID values differ across instances because each server numbers content independently.
- The output returns at most five recent posts and five recent comments.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/lemmy/profile.json`](../../../catalog/models/lemmy/profile.json) · Store page: https://www.sandbase.ai/model/lemmy/profile
