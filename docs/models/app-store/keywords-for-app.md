# App Store Keyword Rankings API: pricing, parameters and code examples

`app-store/keywords-for-app` · data API · App Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/app-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=app-store%2Fkeywords-for-app#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

List search keyword rankings for an iOS application in the United States App Store using its numeric app ID or store link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fkeywords-for-app#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fkeywords-for-app#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "app-store/keywords-for-app", "app_id": "324684580"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('app-store/keywords-for-app', {'app_id': '324684580'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("app-store/keywords-for-app", {
  "app_id": "324684580"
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
	result, err := c.Run(ctx, "app-store/keywords-for-app", sandbase.Params{
		"app_id": "324684580",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/app-store/keywords-for-app` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum.  |
| `app_id` | string | yes | Apple's numeric app ID, such as 324684580, or the app's apps.apple.com link, from which the digits after id are taken. A Bundle ID such as com.example.app is not accepted and is rejected before the call runs.  |
| `country` | string |  | Storefront for keywords_for_app. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs.  |

## Details

This endpoint returns search keyword ranking positions for a target iOS application. It requires an Apple numeric app ID or a full App Store URL. Data is limited to the United States storefront.

### Use cases

- Track search term positions for an application in the US App Store.
- Compare keyword visibility between competing apps using their numeric IDs.
- Audit organic search rankings following modifications to app store metadata.
- Identify top-ranking search queries associated with a specific application.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/app-store/keywords-for-app" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_id": "389801252"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_id` | string | Yes | Apple's numeric app ID, such as 324684580, or the app's apps.apple.com link, from which the digits after id are taken. A Bundle ID such as com.example.app is not accepted and is rejected before the call runs. |
| `country` | string | No | Storefront for keywords_for_app. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum. |

### Notes

- Accepts a numeric Apple app ID or an apps.apple.com URL, but rejects bundle IDs such as com.example.app.
- Only the United States storefront is supported; omit the country parameter or set it to us.
- The limit parameter accepts integers between 1 and 100, with higher values capped at 100.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/app-store/keywords-for-app.json`](../../../catalog/models/app-store/keywords-for-app.json) · Store page: https://www.sandbase.ai/model/app-store/keywords-for-app
