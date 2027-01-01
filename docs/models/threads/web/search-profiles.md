# Threads Profile Search API (threads/web/search-profiles): pricing, parameters and code examples

`threads/web/search-profiles` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/threads.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fweb%2Fsearch-profiles#inspect)

**Price:** $0.003 per call · **Modes:** sync

Searches Threads user profiles based on a specified text query string. Returns matching user accounts and profile information from the platform.

## Pricing

- **$0.003 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-profiles#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-profiles#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/web/search-profiles", "query": "mark"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/web/search-profiles', {'query': 'mark'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/web/search-profiles", {
  "query": "mark"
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
	result, err := c.Run(ctx, "threads/web/search-profiles", sandbase.Params{
		"query": "mark",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/web/search-profiles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Search query, for example: mark  |

## Details

Returns a list of Threads user accounts that match a text query. You send one `query` string, such as a name or handle, and get back each match with its username, display name, ID, and verification status.

### Use cases

- Find the official Threads account for a brand by searching its name.
- Collect candidate accounts for a keyword to review who uses similar handles.
- Resolve a handle to a numeric user ID before calling other Threads APIs.
- Check whether a matched account is verified and active on Threads.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/web/search-profiles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "OpenAI"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query, for example: mark |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "xdt_api__v1__users__search_connection": {
    "edges": [
      {
        "node": {
          "full_name": "OpenAI",
          "has_onboarded_to_text_post_app": true,
          "id": "63299409527",
          "is_active_on_text_post_app": true,
          "is_verified": true,
          "pk": "63299409527",
          "profile_pic_url": "https://scontent-sea5-1.cdninstagram.com/v/t51.82787-19/788716177_18115256264517…",
          "username": "openai"
        }
      }
    ],
    "inform_module": null
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `xdt_api__v1__users__search_connection.edges[].node.username` | The Threads handle of the matched account, such as `openai`. |
| `xdt_api__v1__users__search_connection.edges[].node.full_name` | The display name shown on the profile. |
| `xdt_api__v1__users__search_connection.edges[].node.id / pk` | The numeric user ID as a string. Both keys hold the same value in the sample. |
| `xdt_api__v1__users__search_connection.edges[].node.is_verified` | Whether the account carries a verified flag. |
| `xdt_api__v1__users__search_connection.edges[].node.is_active_on_text_post_app` | Whether the account is marked active on Threads. |
| `xdt_api__v1__users__search_connection.edges[].node.has_onboarded_to_text_post_app` | Whether the account has completed onboarding to Threads. |
| `xdt_api__v1__users__search_connection.edges[].node.profile_pic_url` | A link to the profile picture image. |

### Notes

- The only input is `query`. A name or handle both work as search text.
- Results are not exact matches only. A search for `OpenAI` also returned accounts like `choi.openai` and `openani.me`, so compare `username` before you pick one.
- Use `id` or `pk` as the user ID in [Threads User Info by ID](user-info-by-id.md), or the `username` in [Threads User Profile](user-info.md).
- To read an account's content, pass the match to [Threads User Posts](user-posts.md).

### Pricing

$0.003 per successful call. Failed calls are not charged.

### Related APIs

- [Threads Post Detail](post-detail.md): Returns detailed information for a specific Threads post using its numeric ID.
- [Threads Post Detail (V2)](post-detail-v2.md): Returns detailed information for a specific Threads post.
- [Threads Recent Content Search](search-recent.md): Searches recent Threads content matching a specified keyword query.

---
Machine-readable: [`catalog/models/threads/web/search-profiles.json`](../../../../catalog/models/threads/web/search-profiles.json) · Store page: https://www.sandbase.ai/model/threads/web/search-profiles
