# App Store Competitor Overlap API: pricing, parameters and code examples

`app-store/competitors` · data API · App Store · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/app-store.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=app-store%2Fcompetitors#inspect)

**Price:** $0.017271 per run in this example (actual price may vary) · **Modes:** sync

List competing iOS app IDs and keyword-overlap metrics for a specified application in the US App Store.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.017271 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.017271)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fcompetitors#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=app-store%2Fcompetitors#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "app-store/competitors", "app_id": "324684580"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('app-store/competitors', {'app_id': '324684580'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("app-store/competitors", {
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
	result, err := c.Run(ctx, "app-store/competitors", sandbase.Params{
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

Same call via the path form: `POST /v1/api/app-store/competitors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | integer |  | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum.  |
| `app_id` | string | yes | Specifies Apple's numeric app identifier, such as the digits after id in an application link. You can also pass a full App Store app URL, and the platform will extract the numeric ID. Do not pass a Bundle ID in…  |
| `country` | string |  | Storefront for competitors. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs.  |

## Details

This endpoint returns competitor app identifiers and keyword-overlap statistics for a specified iOS application. It requires a numeric Apple app ID or a standard App Store product URL. The returned data covers the US storefront and contains numeric IDs and overlap metrics rather than app names.

### Use cases

- Identify direct keyword competitors for a target iOS application in the US storefront.
- Measure the degree of search keyword overlap between an app and adjacent market alternatives.
- Extract competitor app IDs for batch input into app detail lookups.
- Track competitor rank correlation based on search overlap figures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/app-store/competitors" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"app_id": "389801252"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `app_id` | string | Yes | Specifies Apple's numeric app identifier, such as the digits after id in an application link. You can also pass a full App Store app URL, and the platform will extract the numeric ID. Do not pass a Bundle ID in com.example.app format. |
| `country` | string | No | Storefront for competitors. Only the US store is covered: leave it out or pass us; any other country is rejected before the call runs. |
| `limit` | integer | No | The most rows to return in this call, an integer from 1 to 100. The default applies when you leave it out, and a call can return fewer rows. Larger values are accepted and capped at the maximum. |

### Notes

- Accepts a numeric Apple ID or a full App Store URL, but rejects reverse-domain bundle IDs.
- Coverage is restricted to the US storefront; leave country blank or set it to us.
- The limit parameter accepts values from 1 to 100 and caps any higher number at 100.

### Pricing

$0.017271 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/app-store/competitors.json`](../../../catalog/models/app-store/competitors.json) · Store page: https://www.sandbase.ai/model/app-store/competitors
