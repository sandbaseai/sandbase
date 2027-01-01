# Threads Profile Search API (threads/web/search-profiles-v2): pricing, parameters and code examples

`threads/web/search-profiles-v2` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/threads.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fweb%2Fsearch-profiles-v2#inspect)

**Price:** $0.004 per call · **Modes:** sync

Search Threads profiles by keyword. Returns matching user accounts with their profile identifiers, display names, verification status, and avatar image URLs.

## Pricing

- **$0.004 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-profiles-v2#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-profiles-v2#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/web/search-profiles-v2", "query": "jlo"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/web/search-profiles-v2', {'query': 'jlo'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/web/search-profiles-v2", {
  "query": "jlo"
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
	result, err := c.Run(ctx, "threads/web/search-profiles-v2", sandbase.Params{
		"query": "jlo",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/threads/web/search-profiles-v2` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Search query  |
| `end_cursor` | string |  | Pagination cursor  |

## Details

This endpoint returns Threads user profiles matching a search query. It provides core profile metadata such as usernames, display names, account identifiers, and profile image URLs. Pagination allows browsing through matching profiles using an optional cursor.

### Use cases

- Find creator, celebrity, or brand profiles on Threads by keyword.
- Verify account handles and official verification marks for specific names.
- Power user search interfaces inside social discovery tools.
- Retrieve unique account identifiers required for subsequent profile data requests.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/web/search-profiles-v2" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "jlo"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Search query |
| `end_cursor` | string | No | Pagination cursor |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "has_more": false,
  "next_cursor": null,
  "results": [
    {
      "full_name": "Jennifer Lopez",
      "has_onboarded_to_text_post_app": true,
      "id": "63166822761",
      "is_verified": true,
      "pk": "63166822761",
      "profile_pic_url": "https://scontent-ord5-1.cdninstagram.com/v/t51.82787-19/941023665_17994209871110762_8238617066467863235_n.jpg?stp=dst-jpg_s150x150_tt6&_nc_cat=105&_nc_map=ur...",
      "username": "jlo"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `has_more` | Indicates whether additional pages of matching profiles are available. |
| `next_cursor` | Cursor value to supply on the next request to fetch the next page, or null on the final page. |
| `results[]` | List of user profiles matching the search criteria. |
| `results[].id` | Unique numeric identifier for the account as a string. |
| `results[].pk` | Primary key identifier for the user account. |
| `results[].username` | Unique account handle on Threads. |
| `results[].full_name` | Display name configured on the user profile. |
| `results[].is_verified` | Indicates whether the account has a verified badge. |
| `results[].profile_pic_url` | Direct URL to the account avatar image. |

### Notes

- Omit end_cursor on the initial request, then pass the next_cursor value from the previous page to advance pagination.
- Each page yields up to 20 deduplicated profiles.
- Pagination results remain valid for one hour before a new search query is required.

### Pricing

$0.004 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/threads/web/search-profiles-v2.json`](../../../../catalog/models/threads/web/search-profiles-v2.json) · Store page: https://www.sandbase.ai/model/threads/web/search-profiles-v2
