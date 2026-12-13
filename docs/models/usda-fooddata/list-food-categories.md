# USDA FoodData List Food Categories API: pricing, parameters and code examples

`usda-fooddata/list-food-categories` · data API · USDA FoodData Central · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

To see how FoodData Central groups foods of a data type, or to resolve a category code.

## Pricing

- **$0.01 per call** (USD)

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

The food category list of one data type (GET /portal-data/external/foundationSRFoodCategoryList, sRLegacySRFoodCategoryList or surveyWWEIAFoodCategoryList): the Foundation and SR Legacy food groups with their 4-digit codes (Dairy and Egg Products 0100, ...) and the WWEIA food categories of Survey (FNDDS) foods (code is null there). Category descriptions are what `search_foods` reports as `food_category` and `get_food` as `food_category.description`.

### When to use

To see how FoodData Central groups foods of a data type, or to resolve a category code.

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

### Notes

- Data comes from USDA FoodData through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/usda-fooddata/list-food-categories.json`](../../../catalog/models/usda-fooddata/list-food-categories.json) · Store page: https://www.sandbase.ai/model/usda-fooddata/list-food-categories
