# Google Play Bulk App Metrics API: pricing, parameters and code examples

`google-play/bulk-metrics` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fbulk-metrics#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

Get keyword performance metrics and shared ranking keywords for multiple Google Play apps using package names.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fbulk-metrics#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fbulk-metrics#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/bulk-metrics", "app_ids": ["com.google.android.youtube"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/bulk-metrics', {'app_ids': ['com.google.android.youtube']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/bulk-metrics", {
  "app_ids": [
    "com.google.android.youtube"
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
	result, err := c.Run(ctx, "google-play/bulk-metrics", sandbase.Params{
		"app_ids": []any{"com.google.android.youtube"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-play/bulk-metrics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or…  |
| `app_ids` | array | yes | The apps for bulk_metrics (1 to 20) or keyword_intersection (2 to 10), as an array or a comma-separated string of Android package names, the value after ?id= in a Play Store link, such as com.spotify.music. Only the US…  |
| `country` | string |  | Storefront for bulk_metrics. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs.  |

## Details

This API returns aggregate keyword metrics or shared keyword rankings across multiple Android applications from the US Google Play store. It accepts a list of package identifiers, an optional country flag, and a result limit. Applications that lack keyword information are omitted from the output.

### Use cases

- Identify overlapping search terms that multiple direct competitors rank for simultaneously.
- Benchmark keyword presence across a portfolio of up to twenty Android applications.
- Compare search term visibility between rival apps within the same category.
- Filter out and inspect active keyword profiles for newly released applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/bulk-metrics" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_ids": ["com.spotify.music", "com.soundcloud.android"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_ids` | array<string> | Yes | The apps for bulk_metrics (1 to 20) or keyword_intersection (2 to 10), as an array or a comma-separated string of Android package names, the value after ?id= in a Play Store link, such as com.spotify.music. Only the US store is covered. On bulk_metrics each app gets one row and an app without data is left out; on keyword_intersection each row is one keyword they all rank for. Any other count is rejected before the call runs. |
| `country` | string | No | Storefront for bulk_metrics. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs. |
| `limit` | integer | No | Positive integer (≥1): the maximum number of results to return; omit it to get every result from this call. Setting it only trims the response to at most this many and never fetches more; billing is the same with or without limit, whatever the value. |

### Notes

- Pass 1 to 20 package names for bulk metrics, or 2 to 10 package names for keyword intersection queries.
- Only the US store is supported; leave the country parameter empty or set it to 'us'.
- Apps with no keyword records are omitted from the returned results.
- The limit parameter restricts the count of returned rows without altering the data scope.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/bulk-metrics.json`](../../../catalog/models/google-play/bulk-metrics.json) · Store page: https://www.sandbase.ai/model/google-play/bulk-metrics
