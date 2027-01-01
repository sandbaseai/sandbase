# Threads Recent Content Search API (threads/web/search-recent): pricing, parameters and code examples

`threads/web/search-recent` · data API · Threads · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../../docs/platforms/threads.md) · [Browse by type](../../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=threads%2Fweb%2Fsearch-recent#inspect)

**Price:** $0.002 per call (free daily quota) · **Modes:** sync

Searches recent public Threads posts matching a specified keyword or hashtag.

## Pricing

- **$0.002 per call** (USD)
- Free quota: 100 calls/day per organization (shared across free-quota APIs).

[Check eligibility and remaining calls](https://sandbaseai.github.io/cli/api-quota/?model=threads%2Fweb%2Fsearch-recent) · [查询适用条件和剩余额度](https://sandbaseai.github.io/cli/zh/api-quota/?model=threads%2Fweb%2Fsearch-recent)

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-recent#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=threads%2Fweb%2Fsearch-recent#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "threads/web/search-recent", "query": "bitcoin"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('threads/web/search-recent', {'query': 'bitcoin'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("threads/web/search-recent", {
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
	result, err := c.Run(ctx, "threads/web/search-recent", sandbase.Params{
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

Same call via the path form: `POST /v1/api/threads/web/search-recent` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Search query, for example: bitcoin  |
| `end_cursor` | string |  | Deprecated compatibility field. The current upstream does not support cursor pagination.  |

## Details

Search recent public posts on Threads by providing a keyword or hashtag in `query`.

### Use cases

- Track recent Threads discussions around specific topics or brands.
- Monitor breaking news and emerging trends across the platform.
- Collect search result feeds for analytical and monitoring tools.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/threads/web/search-recent" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "<query>"}'
```

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Keyword or hashtag to search for, for example: bitcoin |
| `end_cursor` | string | No | Deprecated compatibility field; currently ignored because the upstream does not support cursor pagination. |

### Pricing

Flat price per call. Failed calls, including lookups whose target does not exist, are not charged.

### Related APIs

- [Threads Post Detail](post-detail.md): Returns detailed information for a specific Threads post using its numeric ID.
- [Threads Post Detail (V2)](post-detail-v2.md): Returns detailed information for a specific Threads post.
- [Threads Profile Search](search-profiles.md): Searches Threads user profiles based on a specified text query string.

---
Machine-readable: [`catalog/models/threads/web/search-recent.json`](../../../../catalog/models/threads/web/search-recent.json) · Store page: https://www.sandbase.ai/model/threads/web/search-recent
