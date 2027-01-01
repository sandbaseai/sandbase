# Channel3 Brands Search API (channel3/brands-search): pricing, parameters and code examples

`channel3/brands-search` · data API · Channel3 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/channel3.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=channel3%2Fbrands-search#inspect)

**Price:** $0 per run · **Modes:** async

Find brands by name or keyword, optionally within categories, to filter product searches.

## Pricing

- **$0 per run** (USD)
- Formula: `0`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=channel3%2Fbrands-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=channel3%2Fbrands-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: async (default `async`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "channel3/brands-search", "query": "Nike"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('channel3/brands-search', {'query': 'Nike'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("channel3/brands-search", {
  "query": "Nike"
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
	result, err := c.Run(ctx, "channel3/brands-search", sandbase.Params{
		"query": "Nike",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

With plain HTTP, async runs return `{"id", "status": "pending"}`. Poll until `completed` or `failed`:

```bash
curl https://api.sandbase.ai/v1/run/$RUN_ID -H "Authorization: Bearer $SANDBASE_API_KEY"
```

Same call via the path form: `POST /v1/api/channel3/brands-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Results to return, 1-20. Channel3 default: 5. range 1–20 |
| `query` | string | yes | Brand name or free text, e.g. 'Nike', 'lululemon'.  |
| `category_ids` | array |  | Only those selling in these categories, by category slug (from category search). Matches within each category's top 1,000.  |

## Details

Find brands by name or keyword, optionally within categories, to filter product searches.

---
Machine-readable: [`catalog/models/channel3/brands-search.json`](../../../catalog/models/channel3/brands-search.json) · Store page: https://www.sandbase.ai/model/channel3/brands-search
