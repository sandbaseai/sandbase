# USDA FoodData Search Foods by Nutrient API: pricing, parameters and code examples

`usda-fooddata/search-foods-by-nutrient` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To find which foods have data for a specific nutrient, or the richest sources of it; `get_food` then gives the full record.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usda-fooddata/search-foods-by-nutrient", "nutrient_id": 1051}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usda-fooddata/search-foods-by-nutrient', {'nutrient_id': 1051})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usda-fooddata/search-foods-by-nutrient", {
  "nutrient_id": 1051
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usda-fooddata/search-foods-by-nutrient", sandbase.Params{
	"nutrient_id": 1051,
})
```

Same call via the path form: `POST /v1/api/usda-fooddata/search-foods-by-nutrient` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `page_size` | number |  | Page size.  |
| `data_types` | array |  | Restrict to these data types; omitted means all.  |
| `nutrient_id` | number | yes | FoodData Central nutrient id (from `list_nutrients`): 1176 Biotin, 1096 Chromium, 1102 Molybdenum, 1100 Iodine, 1210 Tryptophan, 1003 Protein, 1051 Water.  |
| `sort_direction` | string |  | Order by nutrient value; the portal's default is descending (richest first).  |

## Details

This endpoint performs a nutrient-centric search to return foods that contain a specific nutrient, ranked by amount per 100 grams. It requires a FoodData Central nutrient ID, with optional filters for dataset types, sort direction, and pagination. Use this to identify which food items contain a given nutrient and locate top dietary sources.

### Use cases

- Rank foods by concentration to find the richest dietary sources of a specific nutrient.
- Check coverage to see how many Foundation or SR Legacy foods include data for a micronutrient like biotin or iodine.
- Retrieve FoodData Central IDs (fdc_id) to look up comprehensive nutritional profiles in downstream requests.
- Find branded or survey food products containing specific fortification or macro levels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usda-fooddata/search-foods-by-nutrient" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"nutrient_id": 1051}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `data_types` | array<string> | No | Restrict to these data types; omitted means all. |
| `nutrient_id` | number | Yes | FoodData Central nutrient id (from `list_nutrients`): 1176 Biotin, 1096 Chromium, 1102 Molybdenum, 1100 Iodine, 1210 Tryptophan, 1003 Protein, 1051 Water. |
| `page` | number | No | Page. |
| `page_size` | number | No | Page size. |
| `sort_direction` | string | No | Order by nutrient value; the portal's default is descending (richest first). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "counts_by_data_type": {
    "Branded": 926,
    "Foundation": 519,
    "SR Legacy": 14709,
    "Survey (FNDDS)": 22080
  },
  "data_types": null,
  "nutrient": {
    "id": 1051,
    "name": "Water",
    "number": "255",
    "unit": "g"
  },
  "observed_at_ms": 1797262640393,
  "page": 1,
  "page_size": 25,
  "results": [
    {
      "data_type": "Branded",
      "description": "VANILLA VERY-HIGH-PROTEIN NUTRITION, VANILLA",
      "fdc_id": 1838050,
      "food_weight": 240,
      "identifier": "070074507750",
      "identifier_type": "UPC/GTIN",
      "measure": "100 g",
      "measure_value": 5940,
      "url": "https://fdc.nal.usda.gov/food-details/1838050/nutrients",
      "value": 2480
    }
  ],
  "source_url": "https://fdc.nal.usda.gov/portal-data/external/nutrientList/search",
  "total_hits": 38234,
  "total_pages": 1530
}
```

### Response fields

| Field | Meaning |
|---|---|
| `nutrient.id` | The unique FoodData Central numeric identifier for the queried nutrient. |
| `nutrient.name` | The common display name of the queried nutrient, such as Water or Protein. |
| `nutrient.unit` | The standard unit of measurement for the nutrient values, such as g or mg. |
| `counts_by_data_type` | An object breaking down the count of matching foods across dataset categories such as Branded, Foundation, and SR Legacy. |
| `total_hits` | The total number of food items in the database that contain the queried nutrient. |
| `results[].fdc_id` | The unique FoodData Central identifier for the food item. |
| `results[].description` | The name or text description of the food item. |
| `results[].data_type` | The source dataset category the food belongs to, such as Branded or SR Legacy. |
| `results[].value` | The amount of the queried nutrient present per 100 grams of the food item, expressed in nutrient.unit. |
| `results[].identifier` | The native product identifier, such as a UPC/GTIN barcode number, NDB number, or food code. |

### Notes

- Use the internal nutrient ID rather than the nutrient number; valid IDs can be found via [usda-fooddata/list-nutrients](/apis/usda-fooddata/list-nutrients).
- Once you identify relevant foods, fetch their complete profile using [usda-fooddata/get-food](/apis/usda-fooddata/get-food).
- Pagination defaults to 25 items per page (up to 100), sorted descending by nutrient value unless configured otherwise.
- Invalid nutrient IDs return a not_found status, whereas valid nutrients that appear in no food items return an empty results array with zero total hits.
- Data comes from USDA FoodData and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/search-foods-by-nutrient.json`](../../../catalog/models/usda-fooddata/search-foods-by-nutrient.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/search-foods-by-nutrient
