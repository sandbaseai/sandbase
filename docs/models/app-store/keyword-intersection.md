# App Store Keyword Intersection API: pricing, parameters and code examples

`app-store/keyword-intersection` · data API · App Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/app-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=app-store%2Fkeyword-intersection#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

Get shared search keywords and rank positions across multiple iOS apps in the US App Store. Takes 2 to 10 Apple app IDs to find overlapping rankings.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fkeyword-intersection#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fkeyword-intersection#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "app-store/keyword-intersection", "app_ids": ["324684580", "389801252"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('app-store/keyword-intersection', {'app_ids': ['324684580', '389801252']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("app-store/keyword-intersection", {
  "app_ids": [
    "324684580",
    "389801252"
  ]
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
	result, err := c.Run(ctx, "app-store/keyword-intersection", sandbase.Params{
		"app_ids": []any{"324684580", "389801252"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/app-store/keyword-intersection` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum.  |
| `app_ids` | array | yes | The apps for bulk_metrics (1 to 20) or keyword_intersection (2 to 10), as an array or a comma-separated string of Apple numeric IDs, the digits after id in an app link, such as 324684580. Only the US store is covered.…  |
| `country` | string |  | Storefront for keyword_intersection. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs.  |

## Details

This endpoint returns keywords that all specified iOS applications rank for in search results, including each app's position. It requires between 2 and 10 numeric Apple app IDs and targets the US storefront. Results can be constrained using an optional limit parameter.

### Use cases

- Compare search keyword rankings across direct competitor apps.
- Identify overlapping search terms shared by leading apps in a category.
- Evaluate keyword overlap before planning metadata optimization strategies.
- Benchmark an app's search positions against a group of peer apps on mutual keywords.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/app-store/keyword-intersection" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_ids": ["324684580", "1017492454"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_ids` | array<string> | Yes | The apps for bulk_metrics (1 to 20) or keyword_intersection (2 to 10), as an array or a comma-separated string of Apple numeric IDs, the digits after id in an app link, such as 324684580. Only the US store is covered. On bulk_metrics each app gets one row and an app without data is left out; on keyword_intersection each row is one keyword they all rank for. Any other count is rejected before the call runs. |
| `country` | string | No | Storefront for keyword_intersection. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum. |

### Notes

- Accepts between 2 and 10 numeric Apple app IDs formatted as an array of strings.
- Coverage is restricted to the US storefront; pass "us" or omit the country parameter.
- The limit parameter accepts values from 1 to 100, and larger values are automatically capped at 100.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/app-store/keyword-intersection.json`](../../../catalog/models/app-store/keyword-intersection.json) · Store page: https://www.sandbase.ai/model/app-store/keyword-intersection
