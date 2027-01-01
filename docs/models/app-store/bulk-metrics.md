# App Store Bulk Metrics API: pricing, parameters and code examples

`app-store/bulk-metrics` · data API · App Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/app-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=app-store%2Fbulk-metrics#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

Get keyword and ranking metrics for multiple iOS applications in the US App Store using their numeric Apple IDs.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fbulk-metrics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fbulk-metrics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "app-store/bulk-metrics", "app_ids": ["324684580"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('app-store/bulk-metrics', {'app_ids': ['324684580']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("app-store/bulk-metrics", {
  "app_ids": [
    "324684580"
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
	result, err := c.Run(ctx, "app-store/bulk-metrics", sandbase.Params{
		"app_ids": []any{"324684580"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/app-store/bulk-metrics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `app_ids` | array | yes | The apps for bulk_metrics (1 to 20) or keyword_intersection (2 to 10), as an array or a comma-separated string of Apple numeric IDs, the digits after id in an app link, such as 324684580. Only the US store is covered.…  |
| `country` | string |  | Storefront for bulk_metrics. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs.  |

## Details

This endpoint returns ranking and keyword metrics for multiple iOS applications in the US storefront. It requires a list of numeric Apple application IDs and accepts an optional result limit. Applications without keyword or ranking records are omitted from the results.

### Use cases

- Compare keyword performance and rankings across a list of competing iOS apps.
- Retrieve visibility metrics for an internal portfolio of apps in a single query.
- Identify overlapping search queries shared across multiple competitor apps.
- Track keyword coverage changes across multiple products in the US App Store.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/app-store/bulk-metrics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_ids": ["324684580", "1017492454"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_ids` | array<string> | Yes | The apps for bulk_metrics (1 to 20) or keyword_intersection (2 to 10), as an array or a comma-separated string of Apple numeric IDs, the digits after id in an app link, such as 324684580. Only the US store is covered. On bulk_metrics each app gets one row and an app without data is left out; on keyword_intersection each row is one keyword they all rank for. Any other count is rejected before the call runs. |
| `country` | string | No | Storefront for bulk_metrics. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Notes

- Requests accept between 1 and 20 numeric Apple IDs provided as an array or comma-separated string.
- Only the United States storefront is supported; omit the country parameter or specify 'us'.
- Applications that lack ranking or keyword data are excluded from the output.
- The limit parameter restricts the maximum number of records returned in the response.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/app-store/bulk-metrics.json`](../../../catalog/models/app-store/bulk-metrics.json) · Store page: https://www.sandbase.ai/model/app-store/bulk-metrics
