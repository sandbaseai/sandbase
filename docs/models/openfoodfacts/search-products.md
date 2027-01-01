# Open Food Facts Product Search API (openfoodfacts/search-products): pricing, parameters and code examples

`openfoodfacts/search-products` · data API · Open Food Facts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/open-food-facts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=openfoodfacts%2Fsearch-products#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Discover food products matching a brand, ingredient, or product name, then call get_product with a barcode for full nutrition facts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=openfoodfacts%2Fsearch-products#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=openfoodfacts%2Fsearch-products#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openfoodfacts/search-products", "query": "nutella"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openfoodfacts/search-products', {'query': 'nutella'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("openfoodfacts/search-products", {
  "query": "nutella"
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
	result, err := c.Run(ctx, "openfoodfacts/search-products", sandbase.Params{
		"query": "nutella",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/openfoodfacts/search-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page number.  |
| `query` | string | yes | Free-text search query, e.g. nutella, oat milk, organic pasta.  |
| `page_size` | number |  | Number of products per page (1-50).  |
| `continuation` | string |  | Cursor from a previous call's continuation.  |

## Details

This endpoint searches the Open Food Facts database using free-text keywords like product names, brands, or ingredients. It returns a paginated list of matching items with core metadata including barcodes, brand names, product titles, image links, and summary nutrition indicators. To perform a search, provide a query string alongside optional pagination controls.

### Use cases

- Search for packaged foods by brand name or keyword to retrieve their barcodes.
- Filter and display high-level nutritional scores such as Nutri-Score and NOVA groups for search results.
- Locate product packaging images and Open Food Facts web links for search matches.
- Find a product's barcode to subsequently query detailed ingredient and nutrient data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openfoodfacts/search-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "nutella"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `continuation` | string | No | Cursor from a previous call's continuation. |
| `page` | number | No | 1-based page number. |
| `page_size` | number | No | Number of products per page (1-50). |
| `query` | string | Yes | Free-text search query, e.g. nutella, oat milk, organic pasta. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 359,
  "items": [
    {
      "brands": [
        "xx:nutella"
      ],
      "categories": [],
      "code": "0009800870028",
      "countries": [
        "en:united-states"
      ],
      "ecoscore_grade": null,
      "image_url": "https://images.openfoodfacts.org/images/products/000/980/087/0028/front_en.3.200.jpg",
      "nova_group": null,
      "nutriscore_grade": "unknown",
      "product_name": "Nutella",
      "product_url": "https://world.openfoodfacts.org/product/0009800870028",
      "quantity": null
    }
  ],
  "page": 1,
  "page_size": 10,
  "query": "nutella",
  "source_url": "https://search.openfoodfacts.org/search?q=nutella&page=1&page_size=10&fields=code%2Cproduct_name%2Cbrands%2Ccategories%2Cnutriscore_grade%2Cecoscore_grade%2C..."
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of products matching the search query across all pages. |
| `items[].code` | The barcode string uniquely identifying the product (such as UPC or EAN). |
| `items[].product_name` | The primary commercial name of the food product. |
| `items[].brands[]` | Brand identifiers associated with the product, typically prefixed with a language code. |
| `items[].categories[]` | Standardized category identifiers the product belongs to, formatted with language prefixes. |
| `items[].image_url` | Direct URL pointing to a thumbnail or preview photo of the product packaging. |
| `items[].nutriscore_grade` | Nutri-Score letter grade ranging from a to e, or 'unknown' if not calculated. |
| `items[].nova_group` | NOVA food processing level represented as an integer from 1 to 4, or null if uncalculated. |
| `items[].quantity` | Net quantity or volume of the package including units, such as '13oz' or '750g'. |
| `page` | The 1-based index of the current page of search results. |

### Notes

- Set `page_size` between 1 and 50 to adjust the number of results returned per request.
- Pagination can be handled via the 1-based `page` parameter or by passing the `continuation` cursor token.
- Use the retrieved `items[].code` value with [openfoodfacts/get-product](get-product.md) to fetch comprehensive nutrient values and full ingredient breakdowns.
- Data comes from Open Food Facts and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openfoodfacts/search-products.json`](../../../catalog/models/openfoodfacts/search-products.json) · Store page: https://www.sandbase.ai/model/openfoodfacts/search-products
