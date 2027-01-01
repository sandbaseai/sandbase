# Pinduoduo Product Details API: pricing, parameters and code examples

`pinduoduo/product-detail` · data API · Pinduoduo · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/pinduoduo.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=pinduoduo%2Fproduct-detail#inspect)

**Price:** $0.008334 per run in this example (actual price may vary) · **Modes:** sync

Retrieve detailed product information, pricing tiers, stock levels, and SKU specifications from Pinduoduo using a product ID or link.

## Pricing

- Depends on parameters ().

| parameters | USD |
|---|---|
| defaults | 0.008334 |

Formula: `(output.data?.refund?.status ?? output.body?.refund?.status ?? "") == "succeeded" ? 0.0 : (0.008334)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fproduct-detail#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=pinduoduo%2Fproduct-detail#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pinduoduo/product-detail", "product_id": "850985853262"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('pinduoduo/product-detail', {'product_id': '850985853262'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("pinduoduo/product-detail", {
  "product_id": "850985853262"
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
	result, err := c.Run(ctx, "pinduoduo/product-detail", sandbase.Params{
		"product_id": "850985853262",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/pinduoduo/product-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | string | yes | The product: its product ID (goods_id, a digit string such as 850985853262, the id on search and other product rows) or a product link carrying goods_id. Other forms are rejected.  |

## Details

This endpoint returns complete catalog details for an individual Pinduoduo item, covering single-item and group-buy prices, inventory, seller attributes, and SKU variants. It accepts either a numeric goods ID or a standard item link. Products that are inactive or missing return an empty response.

### Use cases

- Track group-buy versus single-order pricing across all SKU configurations.
- Monitor live stock counts and catalog availability for specific merchandise.
- Extract category IDs, brand IDs, and seller IDs for e-commerce market mapping.
- Inspect review volumes and customer review tags across competitor items.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/pinduoduo/product-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": "895891365877"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | string | Yes | The product: its product ID (goods_id, a digit string such as 850985853262, the id on search and other product rows) or a product link carrying goods_id. Other forms are rejected. |

### Notes

- Input requires a numeric product ID (goods_id) or a product URL containing the goods_id.
- Items that do not exist or have been taken down return an empty result.
- Counts originally displayed on the platform in 万 are converted to integers, setting the estimated flags to true.
- Full-length promotional images from the bottom of the product description are excluded.

### Pricing

$0.008334 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/pinduoduo/product-detail.json`](../../../catalog/models/pinduoduo/product-detail.json) · Store page: https://www.sandbase.ai/model/pinduoduo/product-detail
