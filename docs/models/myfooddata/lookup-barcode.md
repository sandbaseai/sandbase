# MyFoodData Barcode Lookup API: pricing, parameters and code examples

`myfooddata/lookup-barcode` · data API · MyFoodData · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/myfooddata.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=myfooddata%2Flookup-barcode#inspect)

**Price:** variable (reference: $0.001) · **Modes:** sync

Resolve a retail grocery UPC/GTIN barcode to its USDA FDC ID and calorie summary, then optionally pass the fdc_id to get_food_nutrition for full label nutrients and ingredients.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=myfooddata%2Flookup-barcode#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=myfooddata%2Flookup-barcode#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "myfooddata/lookup-barcode", "upc": "20812218"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('myfooddata/lookup-barcode', {'upc': '20812218'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("myfooddata/lookup-barcode", {
  "upc": "20812218"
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
	result, err := c.Run(ctx, "myfooddata/lookup-barcode", sandbase.Params{
		"upc": "20812218",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/myfooddata/lookup-barcode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `upc` | string | yes | 8 to 14 digit numeric UPC/EAN/GTIN barcode (e.g. '0049000028904'). Pattern: ^[0-9]{8,14}$.  |

## Details

This API looks up packaged food products in the USDA Branded Foods database using an 8 to 14 digit barcode. It returns a list of matching items containing their USDA FoodData Central IDs, product titles, brand owners, serving sizes, and calorie counts. It requires a single numeric UPC, EAN, or GTIN string.

### Use cases

- Identify grocery products and their USDA identifiers from barcode scans in a diet-tracking app.
- Display quick calorie and portion estimates directly from retail packaging barcodes.
- Map supermarket inventory UPCs to web-accessible nutrition facts pages.
- Obtain FDC IDs to fetch comprehensive nutrient and ingredient data from downstream endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/myfooddata/lookup-barcode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upc": "0049000028904"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upc` | string | Yes | 8 to 14 digit numeric UPC/EAN/GTIN barcode (e.g. '0049000028904'). Pattern: ^[0-9]{8,14}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "results": [
    {
      "brand_owner": "The Coca-Cola Company",
      "calories_per_serving": 138,
      "fdc_id": 2530192,
      "name": "Coca-cola - Coca-cola fridge pack cans, 12 fl oz, 12 pack",
      "serving_description": null,
      "url": "https://tools.myfooddata.com/nutrition-facts/2530192/100g/1"
    }
  ],
  "upc": "0049000028904"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `upc` | The barcode string queried in the request. |
| `results[]` | List of food product records matching the queried barcode. |
| `results[].fdc_id` | The numeric USDA FoodData Central identifier for the product. |
| `results[].name` | The commercial product name and package description. |
| `results[].brand_owner` | The company or brand owner responsible for the product. |
| `results[].calories_per_serving` | The energy value per serving expressed in calories. |
| `results[].serving_description` | The household serving measurement (such as container or volume size), or null if not reported. |
| `results[].url` | Web URL pointing to the full nutrition facts panel on MyFoodData. |

### Notes

- The `upc` parameter must be an 8 to 14 digit numeric string matching the regular expression `^[0-9]{8,14}$`.
- A single barcode can return multiple records if different package sizes, regional variants, or historical submissions exist under the same code.
- To retrieve complete ingredient lists and micronutrient breakdowns, pass the returned `results[].fdc_id` to [myfooddata/get-food-nutrition](get-food-nutrition.md).
- Data comes from MyFoodData and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/myfooddata/lookup-barcode.json`](../../../catalog/models/myfooddata/lookup-barcode.json) · Store page: https://www.sandbase.ai/model/myfooddata/lookup-barcode
