# USDA FoodData List Food Categories API: pricing, parameters and code examples

`usda-fooddata/list-food-categories` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To see how FoodData Central groups foods of a data type, or to resolve a category code.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usda-fooddata/list-food-categories", "data_type": "Foundation"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('usda-fooddata/list-food-categories', {'data_type': 'Foundation'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("usda-fooddata/list-food-categories", {
  "data_type": "Foundation"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "usda-fooddata/list-food-categories", sandbase.Params{
	"data_type": "Foundation",
})
```

Same call via the path form: `POST /v1/api/usda-fooddata/list-food-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `data_type` | string | yes | Branded foods have no portal category list (their GPC category is a free string on each record).  |

## Details

This API returns the food categories and classification codes associated with a specific USDA FoodData Central data type. It requires a single input parameter, `data_type`, representing datasets like Foundation, SR Legacy, or Survey (FNDDS).

### Use cases

- Resolving a 4-digit category code to its official food group title for Foundation and SR Legacy foods.
- Populating category filter dropdowns prior to querying foods via [usda-fooddata/search-foods](/apis/usda-fooddata/search-foods).
- Verifying the category structure and descriptions used across USDA survey datasets.
- Cross-referencing category descriptions returned in the `food_category` field of individual food records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/usda-fooddata/list-food-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"data_type": "Foundation"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `data_type` | string | Yes | Branded foods have no portal category list (their GPC category is a free string on each record). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "code": "1800",
      "description": "Baked Products",
      "id": 18
    }
  ],
  "count": 19,
  "data_type": "Foundation",
  "observed_at_ms": 1797167819883,
  "source_url": "https://fdc.nal.usda.gov/portal-data/external/foundationSRFoodCategoryList"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `categories[]` | List of category definitions associated with the requested data type. |
| `categories[].code` | The 4-digit food group code string for Foundation and SR Legacy foods, or null for Survey categories. |
| `categories[].description` | The text name of the food category, matching the category labels returned in food search queries. |
| `categories[].id` | The internal numeric identifier for the food category. |
| `count` | The total number of category objects returned in the categories array. |
| `data_type` | The food dataset type that was requested, such as Foundation. |
| `observed_at_ms` | Timestamp of the data observation expressed in milliseconds since the Unix epoch. |
| `source_url` | The URL of the USDA FoodData Central portal endpoint from which the category list was retrieved. |

### Notes

- Category descriptions in this list match the `food_category` field in [usda-fooddata/search-foods](/apis/usda-fooddata/search-foods) and `food_category.description` in [usda-fooddata/get-food](/apis/usda-fooddata/get-food).
- The `code` field is only populated with 4-digit strings for Foundation and SR Legacy datasets; Survey (WWEIA) records return null for this field.
- Data comes from USDA FoodData and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/list-food-categories.json`](../../../catalog/models/usda-fooddata/list-food-categories.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/list-food-categories
