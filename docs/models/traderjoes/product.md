# Trader Joe's Product API (traderjoes/product): pricing, parameters and code examples

`traderjoes/product` · data API · Trader Joe's · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/trader-joe-s.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=traderjoes%2Fproduct#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

One Trader Joe's product by SKU as published for a store: price, size, availability, description, category path, images, full nutrition facts panels (serving size, calories, per-nutrient amount and % daily value),…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=traderjoes%2Fproduct#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=traderjoes%2Fproduct#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "traderjoes/product", "sku": "012491"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('traderjoes/product', {'sku': '012491'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("traderjoes/product", {
  "sku": "012491"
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
	result, err := c.Run(ctx, "traderjoes/product", sandbase.Params{
		"sku": "012491",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/traderjoes/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sku` | string | yes | Trader Joe's SKU, e.g. 012491; shorter digit strings are left-padded to six digits. Pattern: ^[0-9]{1,6}$.  |
| `store_code` | string |  | Trader Joe's store code from stores. Pattern: ^[0-9]{1,5}$.  |

## Details

This API retrieves detailed product data for a single Trader Joe's item, including pricing, in-store availability, ingredients, allergens, and complete nutrition panels. It requires a product SKU and optionally accepts a store code to return store-specific inventory and pricing.

### Use cases

- Verifying product stock and retail prices at a specific store location.
- Displaying dietary information such as ingredient lists, kosher status, and allergen warnings.
- Populating nutrition tracking applications with calorie counts, serving sizes, and nutrient daily value percentages.
- Fetching product catalog metadata including category hierarchy, descriptions, and primary image URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/traderjoes/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sku": "012491"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sku` | string | Yes | Trader Joe's SKU, e.g. 012491; shorter digit strings are left-padded to six digits. Pattern: ^[0-9]{1,6}$. |
| `store_code` | string | No | Trader Joe's store code from stores. Pattern: ^[0-9]{1,5}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "allergens": [
    "CONTAINS MILK."
  ],
  "available": true,
  "categories": [
    {
      "id": "2",
      "level": 1,
      "name": "Products",
      "url_key": "default-category"
    }
  ],
  "chain": "trader-joes",
  "characteristics": [
    "Kosher"
  ],
  "country_of_origin": "Product of United States",
  "currency": "USD",
  "description": null,
  "first_published_at": "2023-12-06 23:27:04",
  "fun_tags": [
    "Brunch All Day"
  ],
  "images": {
    "context": null,
    "others": [],
    "primary": "https://www.traderjoes.com/content/dam/trjo/products/m20204/12491.png"
  },
  "ingredients": [
    "PASTEURIZED MILK AND CREAM"
  ],
  "is_new": false,
  "label": null,
  "last_published_at": "2023-12-06 23:27:04",
  "name": "CREAM CHEESE BRICK",
  "nutrition": [
    {
      "calories_per_serving": "90",
      "items": [
        {
          "amount": "9 g",
          "name": "Total Fat",
          "percent_dv": ".12"
        }
      ],
      "panel_id": "1",
      "serving_size": "1 oz (28g/about 2 Tbsp)",
      "servings_per_container": "Serves 8",
      "title": null
    }
  ],
  "observed_at_ms": 1798474233634,
  "price": 1.99,
  "promotion": null,
  "related_products": [],
  "size": 8,
  "size_unit": "Oz",
  "size_unit_code": "179",
  "sku": "012491",
  "source_url": "https://www.traderjoes.com/home/products/pdp/cream-cheese-brick-012491",
  "store_code": "701",
  "story": "A brick, or a block: what's the difference? It seems like a negligible distinction, but we take such distinctions \nseriously-especially when it comes to Trad...",
  "story_html": "<p>A brick, or a block: what’s the difference? It seems like a negligible distinction, but we take such distinctions seriously—especially when it comes to Tr...",
  "title": "Cream Cheese",
  "updated_at": "2026-12-27 16:21:06",
  "url": "https://www.traderjoes.com/home/products/pdp/cream-cheese-brick-012491",
  "usage": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `sku` | The 6-digit product identifier string, padded with leading zeros. |
| `available` | Boolean flag indicating whether the item is available for purchase at the given store. |
| `price` | The product price as a decimal number in the store's currency. |
| `categories[].name` | The label of a category node in the product's hierarchical taxonomy. |
| `allergens[]` | Allergen disclosure strings specified by the manufacturer. |
| `ingredients[]` | Individual ingredient components listed on the product packaging. |
| `nutrition[].calories_per_serving` | The number of calories contained in a single serving, formatted as a string. |
| `nutrition[].items[].percent_dv` | The nutrient's percentage of daily value represented as a decimal fraction string (e.g., '.12' for 12%), or null if not established. |
| `images.primary` | Public URL for the primary front-facing product image. |
| `size` | Package volume or weight quantity, measured in the unit defined by size_unit. |

### Notes

- The sku parameter accepts up to 6 digits; shorter numbers are automatically left-padded with leading zeros.
- To obtain valid store identifiers for the store_code parameter, use [traderjoes/stores](stores.md).
- Passing an invalid or unrecognized SKU returns an error instead of an empty product object.
- Product SKUs can be discovered using keyword queries via [traderjoes/search](search.md).
- Data comes from Trader Joe's and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/traderjoes/product.json`](../../../catalog/models/traderjoes/product.json) · Store page: https://www.sandbase.ai/model/traderjoes/product
