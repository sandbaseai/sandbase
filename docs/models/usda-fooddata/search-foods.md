# USDA FoodData Search Foods API: pricing, parameters and code examples

`usda-fooddata/search-foods` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find FDC ids by name, brand, UPC or to enumerate a data type; then call `get_food` for the full record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usda-fooddata/search-foods"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usda-fooddata/search-foods', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usda-fooddata/search-foods", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usda-fooddata/search-foods", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/usda-fooddata/search-foods` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of 50 results.  |
| `query` | string |  | Search text (food description words, a brand owner, an ingredient or a GTIN/UPC). Empty or omitted lists every food of the selected data types.  |
| `sort_by` | string |  | Sort column: food description (default) or publication date.  |
| `nutrients` | array |  | Keep only these nutrients in each result's `nutrients` list, given as nutrient numbers (203 Protein, 204 Total lipid (fat), 205 Carbohydrate, 208 Energy in kcal, 291 Fiber, 307 Sodium) or nutrient ids (1003, 1004,…  |
| `data_types` | array |  | Data types to include, as FoodData Central names them. Default: all five.  |
| `sort_direction` | string |  | Sort direction.  |
| `include_nutrients` | boolean |  | Include each result's per-100 g nutrient values (the portal returns them with every result). The full vector is 65-120 nutrients per Foundation / SR Legacy food, about 700 KB for a page of 50: pass `nutrients` to keep…  |
| `require_all_words` | boolean |  | Match only foods containing every word of the query (the portal's default); false matches any word.  |

## Details

Searches USDA FoodData Central foods by text query, brand owner, ingredient, or barcode across five data types. It returns a paginated list of matching foods with identifiers, descriptions, publication dates, and optional per-100 g nutrient values. Leaving the query empty returns all foods for the selected data types.

### Use cases

- Look up a packaged product's FDC ID by searching its UPC or GTIN barcode.
- Find raw ingredients and reference foods by keyword within the Foundation or SR Legacy datasets.
- Filter foods by brand owner or ingredient text to collect matching catalog items.
- Enumerate all items in a specific dataset to fetch detailed records using [usda-fooddata/get-food](/apis/usda-fooddata/get-food).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usda-fooddata/search-foods" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `data_types` | array<string> | No | Data types to include, as FoodData Central names them. Default: all five. |
| `include_nutrients` | boolean | No | Include each result's per-100 g nutrient values (the portal returns them with every result). The full vector is 65-120 nutrients per Foundation / SR Legacy food, about 700 KB for a page of 50: pass `nutrients` to keep only the ones you need. |
| `nutrients` | array<string> | No | Keep only these nutrients in each result's `nutrients` list, given as nutrient numbers (203 Protein, 204 Total lipid (fat), 205 Carbohydrate, 208 Energy in kcal, 291 Fiber, 307 Sodium) or nutrient ids (1003, 1004, 1005, 1008, ...) as `list_nutrients` reports them; implies `include_nutrients`. Four nutrients for 50 foods is a few tens of KB instead of ~700 KB. A nutrient a food has no value for is simply absent from that food's list. |
| `page` | number | No | 1-based page of 50 results. |
| `query` | string | No | Search text (food description words, a brand owner, an ingredient or a GTIN/UPC). Empty or omitted lists every food of the selected data types. |
| `require_all_words` | boolean | No | Match only foods containing every word of the query (the portal's default); false matches any word. |
| `sort_by` | string | No | Sort column: food description (default) or publication date. |
| `sort_direction` | string | No | Sort direction. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "counts_by_data_type": {
    "Branded": 434090,
    "Experimental": 116,
    "Foundation": 424,
    "SR Legacy": 7793,
    "Survey (FNDDS)": 5428
  },
  "data_types": [
    "Foundation"
  ],
  "foods": [
    {
      "brand_name": null,
      "brand_owner": null,
      "data_type": "Experimental",
      "description": "A comprehensive characterization of phenolics, amino acids and other minor bioactives of selected honeys and identification of botanical origin markers",
      "fdc_id": 2715733,
      "food_category": null,
      "food_code": null,
      "gtin_upc": null,
      "ingredients": null,
      "market_country": null,
      "ndb_number": null,
      "package_weight": null,
      "published_date": "2024-10-31",
      "score": 1,
      "serving_size": null,
      "serving_size_unit": null,
      "url": "https://fdc.nal.usda.gov/food-details/2715733/nutrients"
    }
  ],
  "observed_at_ms": 1797167820076,
  "page": 1,
  "page_size": 50,
  "query": "",
  "source_url": "https://fdc.nal.usda.gov/portal-data/external/search",
  "total_hits": 447851,
  "total_pages": 8958
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_hits` | Total number of foods matching the search query across all data types. |
| `total_pages` | Total number of pages available at 50 results per page. |
| `counts_by_data_type` | Map containing match counts broken down by data type regardless of applied filters. |
| `foods[].fdc_id` | Unique FoodData Central identifier used to retrieve full details via [usda-fooddata/get-food](/apis/usda-fooddata/get-food). |
| `foods[].data_type` | Data collection type the food belongs to, such as Experimental, Foundation, or Branded. |
| `foods[].description` | Full text description or commercial name of the food item. |
| `foods[].published_date` | Date the food record was published in the database, formatted as YYYY-MM-DD. |
| `foods[].score` | Relevance search score calculated by the text search engine. |
| `foods[].url` | Direct URL to view the food entry on the FoodData Central portal website. |

### Notes

- Pagination is 1-based with a fixed size of 50 items per page; requesting a page beyond total_pages returns a not_found error.
- Setting include_nutrients to true returns full per-100 g nutrient vectors; pass specific nutrient numbers or IDs in nutrients to limit payload size.
- Portion sizes and gram weights are omitted from search results and require calling [usda-fooddata/get-food](/apis/usda-fooddata/get-food).
- Data comes from USDA FoodData and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/search-foods.json`](../../../catalog/models/usda-fooddata/search-foods.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/search-foods
