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
  -d '{"model": "usda-fooddata/search-foods-by-nutrient", "nutrient_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usda-fooddata/search-foods-by-nutrient', {'nutrient_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usda-fooddata/search-foods-by-nutrient", {
  "nutrient_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usda-fooddata/search-foods-by-nutrient", sandbase.Params{
	"nutrient_id": 10,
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

Nutrient-centric search (POST /portal-data/external/nutrientList/search, the web portal's 'Nutrient search'): the foods that carry a value for one nutrient, ranked by amount per 100 g, optionally restricted to data types. Takes the nutrient id from `list_nutrients` (e.g. 1176 Biotin, 1096 Chromium, 1102 Molybdenum, 1100 Iodine, 1210 Tryptophan, 1051 Water), not the nutrient number. Returns the nutrient's reference identity and unit, the matching foods with their FDC id, data type, native identifier (NDB number, UPC/GTIN or food code), value and the portal's household measure, plus `counts_by_data_type` (matching foods per data type across all types). This is the tool for coverage questions: which Foundation or SR Legacy foods have biotin at all. An unknown nutrient id is `not_found`; a nutrient no food carries is a valid empty result. 25 results per page by default (1-100).

### When to use

To find which foods have data for a specific nutrient, or the richest sources of it; `get_food` then gives the full record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usda-fooddata/search-foods-by-nutrient" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"nutrient_id": 10}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "counts_by_data_type": {
    "Branded": 1289,
    "Foundation": 122
  },
  "data_types": [
    "Foundation"
  ],
  "nutrient": {
    "id": 1176,
    "name": "Biotin",
    "number": "416",
    "unit": "µg"
  },
  "observed_at_ms": 1791014882278,
  "page": 1,
  "page_size": 25,
  "results": [
    {
      "data_type": "Foundation",
      "description": "Sorghum bran, white, unenriched, dry, raw",
      "fdc_id": 2710839,
      "food_weight": 45,
      "identifier": "100365",
      "identifier_type": "NDB #",
      "measure": "1 RACC",
      "measure_value": 49,
      "url": "https://fdc.nal.usda.gov/food-details/2710839/nutrients",
      "value": 109
    }
  ],
  "source_url": "https://fdc.nal.usda.gov/portal-data/external/nutrientList/search",
  "total_hits": 122,
  "total_pages": 5
}
```

### Notes

- Data comes from USDA FoodData and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/search-foods-by-nutrient.json`](../../../catalog/models/usda-fooddata/search-foods-by-nutrient.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/search-foods-by-nutrient
