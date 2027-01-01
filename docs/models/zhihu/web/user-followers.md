# Zhihu User Followers API (zhihu/web/user-followers): pricing, parameters and code examples

`zhihu/web/user-followers` · data API · Zhihu · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/zhihu.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=zhihu%2Fweb%2Fuser-followers#inspect)

**Price:** $0.001 per call · **Modes:** sync

Retrieves a paginated list of followers for a specified Zhihu user profile. Supports offset and limit parameters for browsing through follower lists.

## Pricing

- **$0.001 per call** (USD)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fweb%2Fuser-followers#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=zhihu%2Fweb%2Fuser-followers#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

Replace `<user_url_token>` with your own values before running any example. Keep the surrounding JSON structure.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zhihu/web/user-followers", "user_url_token": "<user_url_token>"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('zhihu/web/user-followers', {'user_url_token': '<user_url_token>'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("zhihu/web/user-followers", {
  "user_url_token": "<user_url_token>"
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
	result, err := c.Run(ctx, "zhihu/web/user-followers", sandbase.Params{
		"user_url_token": "<user_url_token>",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/zhihu/web/user-followers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | string |  | Number of users per page  |
| `offset` | string |  | Offset  |
| `user_url_token` | string | yes | User ID  |

## Details

Retrieve follower profiles for a specific Zhihu account using `user_url_token`. You can page through results using `limit` and `offset`.

### Use cases

- Track follower growth and analyze audience demographics for a Zhihu user.
- Inspect connection networks and community interactions between Zhihu accounts.
- Retrieve user lists to power follower analysis dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/zhihu/web/user-followers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"user_url_token": "<user_url_token>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `user_url_token` | string | Yes | User ID |
| `limit` | string | No | Number of users per page |
| `offset` | string | No | Offset |

### Notes

- Specify the user identifier using `user_url_token`.
- Paging is controlled using `limit` and `offset`.

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Zhihu AI Search Stream](ai-search-stream.md): Returns streaming AI search results from Zhihu based on a query prompt.
- [Zhihu Answer Details](answer-detail.md): Retrieves detailed information for a specific Zhihu answer using its numeric ID, including answer text, timestamps, and share links.
- [Zhihu Article Search](article-search-v3.md): Search Zhihu articles and answers by keyword and get titles, excerpts, authors, vote and comment counts, with sorting, content type and time filters plus offse…

---
Machine-readable: [`catalog/models/zhihu/web/user-followers.json`](../../../../catalog/models/zhihu/web/user-followers.json) · Store page: https://www.sandbase.ai/model/zhihu/web/user-followers
