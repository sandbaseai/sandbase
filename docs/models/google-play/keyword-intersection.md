# Google Play Shared Keyword Rankings API: pricing, parameters and code examples

`google-play/keyword-intersection` · data API · Google Play · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/google-play.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=google-play%2Fkeyword-intersection#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

List search keywords that multiple Android apps rank for simultaneously in the US Google Play store. Provide between two and ten package names to view shared keywords and their respective rank positions.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fkeyword-intersection#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=google-play%2Fkeyword-intersection#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/keyword-intersection", "app_ids": ["com.google.android.youtube", "com.google.android.gm"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('google-play/keyword-intersection', {'app_ids': ['com.google.android.youtube', 'com.google.android.gm']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("google-play/keyword-intersection", {
  "app_ids": [
    "com.google.android.youtube",
    "com.google.android.gm"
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
	result, err := c.Run(ctx, "google-play/keyword-intersection", sandbase.Params{
		"app_ids": []any{"com.google.android.youtube", "com.google.android.gm"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/google-play/keyword-intersection` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum.  |
| `app_ids` | array | yes | The apps for bulk_metrics (1 to 20) or keyword_intersection (2 to 10), as an array or a comma-separated string of Android package names, the value after ?id= in a Play Store link, such as com.spotify.music. Only the US…  |
| `country` | string |  | Storefront for keyword_intersection. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs.  |

## Details

This endpoint returns search keywords where all submitted applications appear in search results in the US Google Play store. Each result row contains a shared keyword and the ranking position of every specified app. Requests require an array of two to ten Android package names.

### Use cases

- Identify common search terms where multiple direct competitors rank together.
- Compare ranking positions across rival applications for the same search keywords.
- Discover essential category keywords that all leading apps in a market share.
- Track keyword overlap between your app and industry benchmarks.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/google-play/keyword-intersection" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_ids": ["com.spotify.music", "com.soundcloud.android"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_ids` | array<string> | Yes | The apps for bulk_metrics (1 to 20) or keyword_intersection (2 to 10), as an array or a comma-separated string of Android package names, the value after ?id= in a Play Store link, such as com.spotify.music. Only the US store is covered. On bulk_metrics each app gets one row and an app without data is left out; on keyword_intersection each row is one keyword they all rank for. Any other count is rejected before the call runs. |
| `country` | string | No | Storefront for keyword_intersection. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum. |

### Notes

- Accepts between 2 and 10 Android package IDs as an array of strings or a comma-separated string.
- Only the United States storefront (us) is supported; queries specifying any other country fail.
- The limit parameter controls the maximum rows returned and accepts integers from 1 to 100.
- A keyword appears in the results only if every requested application ranks for it.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/google-play/keyword-intersection.json`](../../../catalog/models/google-play/keyword-intersection.json) · Store page: https://www.sandbase.ai/model/google-play/keyword-intersection
