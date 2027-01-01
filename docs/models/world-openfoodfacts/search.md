# Open Food Facts Product Search API (world-openfoodfacts/search): pricing, parameters and code examples

`world-openfoodfacts/search` · data API · Open Food Facts · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/open-food-facts.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=world-openfoodfacts%2Fsearch#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Search food products by query, brand, category, or Nutri-Score. Retrieve matching barcodes, nutrition facts per 100g, NOVA groups, and summary metadata.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=world-openfoodfacts%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=world-openfoodfacts%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-openfoodfacts/search", "query": "oat milk"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-openfoodfacts/search', {'query': 'oat milk'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("world-openfoodfacts/search", {
  "query": "oat milk"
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
	result, err := c.Run(ctx, "world-openfoodfacts/search", sandbase.Params{
		"query": "oat milk",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/world-openfoodfacts/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lang` | string |  | Language the text is matched in and names are returned in; default `en`. Pattern: ^[a-z]{2}$.  |
| `page` | number |  | 1-based page; the service refuses to page past 10000 hits, so page * page_size must stay within 10000.  |
| `sort` | string |  | `relevance` (default; score order), `popularity` (unique scans, descending) or `recent` (last edit, descending).  |
| `brand` | string |  | Brand tag (`coca-cola`, `oatly`); lower-case slug. A prefix such as the `xx:` on the brand ids `suggest` returns is accepted and stripped.  |
| `query` | string |  | Free text, e.g. `oat milk`. At least one of `query`, `country`, `category`, `brand`, `nutriscore_grade`, `nova_group` is required.  |
| `facets` | boolean |  | When true, return facet counts for `brands_tags`, `nutrition_grades` and `countries_tags` (default false).  |
| `country` | string |  | Selling country as a taxonomy id (`en:france`) or bare slug (`france`, `united-states`). Matched against the index's `countries` taxonomy.  |
| `category` | string |  | Category taxonomy id (`en:oat-milks`) or bare slug (`oat-milks`); `suggest` returns these ids.  |
| `page_size` | number |  | Hits per page, default 24.  |
| `nova_group` | number |  | Nova group.  |
| `nutriscore_grade` | string |  | Nutriscore grade.  |

## Details

The Open Food Facts Search API searches food products using free text and structured filters such as brand, category, country, NOVA group, and Nutri-Score. It requires at least one search criterion (`query`, `brand`, `category`, `country`, `nutriscore_grade`, or `nova_group`). Each matching hit returns summary metadata, nutritional values per 100g, barcode identifiers, and dietary scores.

### Use cases

- Search for products by name and brand to retrieve their barcodes and Nutri-Score grades.
- Filter plant-based food items sold in a specific country to analyze average sugar and saturated fat levels.
- Find relevant barcodes for oat milk products to look up full item details using the product endpoint.
- Retrieve product image links and category tags to populate catalog listings in an application.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-openfoodfacts/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "oat milk"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `brand` | string | No | Brand tag (`coca-cola`, `oatly`); lower-case slug. A prefix such as the `xx:` on the brand ids `suggest` returns is accepted and stripped. |
| `category` | string | No | Category taxonomy id (`en:oat-milks`) or bare slug (`oat-milks`); `suggest` returns these ids. |
| `country` | string | No | Selling country as a taxonomy id (`en:france`) or bare slug (`france`, `united-states`). Matched against the index's `countries` taxonomy. |
| `facets` | boolean | No | When true, return facet counts for `brands_tags`, `nutrition_grades` and `countries_tags` (default false). |
| `lang` | string | No | Language the text is matched in and names are returned in; default `en`. Pattern: ^[a-z]{2}$. |
| `nova_group` | number | No | Nova group. |
| `nutriscore_grade` | string | No | Nutriscore grade. |
| `page` | number | No | 1-based page; the service refuses to page past 10000 hits, so page * page_size must stay within 10000. |
| `page_size` | number | No | Hits per page, default 24. |
| `query` | string | No | Free text, e.g. `oat milk`. At least one of `query`, `country`, `category`, `brand`, `nutriscore_grade`, `nova_group` is required. |
| `sort` | string | No | `relevance` (default; score order), `popularity` (unique scans, descending) or `recent` (last edit, descending). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": {
    "data_license": "ODbL 1.0",
    "images_license": "CC BY-SA 3.0",
    "source_url": "https://world.openfoodfacts.org/",
    "text": "Data from Open Food Facts (https://world.openfoodfacts.org), licensed under the Open Database License (ODbL) with contents under the Database Contents Licens..."
  },
  "count": 980,
  "count_is_exact": true,
  "facets": [],
  "filters": {
    "brand": null,
    "category": null,
    "country": null,
    "nova_group": null,
    "nutriscore_grade": null
  },
  "hits": [
    {
      "allergens_tags": [],
      "barcode": "0028000678098",
      "brands": [
        "nesquik"
      ],
      "brands_tags": [
        "nesquik"
      ],
      "categories_tags": [
        "en:plant-based-foods-and-beverages"
      ],
      "countries_tags": [
        "en:united-states"
      ],
      "ecoscore_grade": "c",
      "generic_name": null,
      "image_small_url": "https://images.openfoodfacts.org/images/products/002/800/067/8098/front_en.3.200.jpg",
      "image_url": "https://images.openfoodfacts.org/images/products/002/800/067/8098/front_en.3.400.jpg",
      "last_modified_t": 1748669460,
      "name": "Oat Milk",
      "nova_group": null,
      "nutriments_100g": {
        "carbohydrates": 20,
        "energy_kcal": 54.1667,
        "energy_kj": null,
        "fat": 1.8875,
        "fiber": null,
        "proteins": 2.5,
        "salt": 0.15625,
        "saturated_fat": 1.25,
        "sodium": 0.0625,
        "sugars": 5
      },
      "nutriscore_grade": "c",
      "quantity": null,
      "unique_scans_n": null,
      "url": "https://world.openfoodfacts.org/product/0028000678098"
    }
  ],
  "lang": "en",
  "observed_at_ms": 1798478219171,
  "page": 1,
  "page_count": 41,
  "page_size": 24,
  "query": "oat milk",
  "sort": "relevance"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of products matching the search query and filters. |
| `hits[].barcode` | The barcode string identifying the product. |
| `hits[].name` | The localized product name in the requested language. |
| `hits[].brands` | A list of brand names associated with the product. |
| `hits[].nutriscore_grade` | The Nutri-Score rating letter (such as 'a', 'b', 'c', or 'unknown'). |
| `hits[].nutriments_100g.energy_kcal` | The energy value of the product per 100 grams, measured in kilocalories. |
| `hits[].nutriments_100g.sugars` | Total sugar content per 100 grams, measured in grams. |
| `hits[].image_url` | The URL pointing to the medium-sized front packaging photo, or null if missing. |
| `hits[].last_modified_t` | The Unix timestamp in seconds when the product record was last modified. |

### Notes

- At least one filter or query parameter (`query`, `country`, `category`, `brand`, `nutriscore_grade`, or `nova_group`) must be supplied.
- Use [world-openfoodfacts/suggest](suggest.md) to discover the exact taxonomy slugs required for `category` and `brand` filters.
- Retrieve the complete product record with ingredients and full nutrition data by passing `hits[].barcode` to [world-openfoodfacts/product](product.md).
- Pagination is 1-based and cannot exceed 10,000 total hits (`page * page_size` must not exceed 10,000).
- Data comes from Open Food Facts and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-openfoodfacts/search.json`](../../../catalog/models/world-openfoodfacts/search.json) · Store page: https://www.sandbase.ai/model/world-openfoodfacts/search
