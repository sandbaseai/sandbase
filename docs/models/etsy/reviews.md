# Etsy Shop Reviews API (etsy/reviews): pricing, parameters and code examples

`etsy/reviews` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/etsy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=etsy%2Freviews#inspect)

**Price:** $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) · **Modes:** sync

List customer feedback and ratings for a specific Etsy storefront using its shop name or URL.

## Pricing

- Depends on parameters (`params.limit`).

| parameters | USD |
|---|---|
| limit=1 | 0.002084 |
| limit=20 | 0.002084 |
| limit=100 | 0.01042 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.002084 * Math.ceil(Math.min(100.0, Math.max(1.0, (params.limit ?? 20) * 1.0)) / 20.0))`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/reviews", "shop": "GlassMystique"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/reviews', {'shop': 'GlassMystique'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("etsy/reviews", {
  "shop": "GlassMystique"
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
	result, err := c.Run(ctx, "etsy/reviews", sandbase.Params{
		"shop": "GlassMystique",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/etsy/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop` | string | yes | Identifies the shop using either its short name or a full URL like https://www.etsy.com/shop/<shop_name>. For the reviews action, it returns shop-level reviews rather than individual listing reviews; for the shop…  |
| `limit` | integer |  | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. default `20`; range 1–100 |
| `page_token` | string |  | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A…  |

## Details

This endpoint returns shop-level reviews and customer feedback from an Etsy store. It requires a shop name or full shop URL, with optional controls for page size and pagination tokens. Results include review items alongside pagination status indicators.

### Use cases

- Track customer satisfaction and recurring feedback themes for a target seller.
- Benchmark competitor review scores and buyer experiences across niche shops.
- Feed Etsy customer ratings into internal merchant analytics dashboards.
- Inspect buyer comments when conducting due diligence on an online merchant.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop": "GlassMystique"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop` | string | Yes | Identifies the shop using either its short name or a full URL like https://www.etsy.com/shop/<shop_name>. For the reviews action, it returns shop-level reviews rather than individual listing reviews; for the shop action, it retrieves general shop metadata. |
| `page_token` | string | No | Page token. Leave it out for the first page, then pass back the previous response's next_page_token exactly as received, with the other parameters unchanged. Each page counts as one call, however many rows it holds. A token is valid for 24 hours; the last page has no next_page_token. |
| `limit` | integer | No | Rows to return, 1 to 100 (default 20). Billed per block of 20 rows. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "action": "reviews",
  "count": 0,
  "next_page_token": null,
  "pagination": {
    "has_more": false,
    "page": 1,
    "stop_reason": "end_of_list"
  },
  "platform": "etsy",
  "refund": {
    "credits": 100,
    "status": "succeeded"
  },
  "results": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `action` | The specific operation executed by the request. |
| `count` | Total number of review records returned in the current batch. |
| `next_page_token` | Cursor token for retrieving the next page of results, or null if on the last page. |
| `pagination.has_more` | Boolean flag indicating whether more review pages are available. |
| `pagination.page` | Current page number within the sequence. |
| `pagination.stop_reason` | Reason the pagination terminated, such as reaching the end of the list. |
| `platform` | Name of the source platform for the data. |
| `results` | Array of shop review records. |

### Notes

- The shop parameter accepts either a short name (e.g., GlassMystique) or a full Etsy shop URL.
- The limit parameter controls the number of returned rows, accepting values from 1 to 100 with a default of 20.
- Pagination tokens remain valid for 24 hours and must be passed with all other parameters kept identical.

### Pricing

$0.002084 per block of 20 rows: the default 20 rows cost $0.002084, up to 100 rows per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/reviews.json`](../../../catalog/models/etsy/reviews.json) · Store page: https://www.sandbase.ai/model/etsy/reviews
