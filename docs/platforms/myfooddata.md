# MyFoodData API: 4 endpoints with pricing and code examples

Call 4 MyFoodData endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`myfooddata/get-food-nutrition`](../models/myfooddata/get-food-nutrition.md) | Get the full nutrition profile and serving-weight table for a known USDA FDC ID (from search_foods, rank_foods_by_nutrient, or… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=myfooddata%2Fget-food-nutrition#inspect) |
| [`myfooddata/lookup-barcode`](../models/myfooddata/lookup-barcode.md) | Resolve a retail grocery UPC/GTIN barcode to its USDA FDC ID and calorie summary, then optionally pass the fdc_id to get_food_nutrition… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=myfooddata%2Flookup-barcode#inspect) |
| [`myfooddata/rank-foods-by-nutrient`](../models/myfooddata/rank-foods-by-nutrient.md) | Answer dietary ranking questions like 'fruits highest in vitamin C', 'vegetables highest in iron per 100g', or 'low-sodium beans and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=myfooddata%2Frank-foods-by-nutrient#inspect) |
| [`myfooddata/search-foods`](../models/myfooddata/search-foods.md) | Search USDA food databases by query with optional pagination. Get matching food items with FoodData Central IDs, names, serving sizes, and… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=myfooddata%2Fsearch-foods#inspect) |

## Quick start

[Preview `myfooddata/get-food-nutrition` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=myfooddata%2Fget-food-nutrition) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "myfooddata/get-food-nutrition", "fdc_id": "171705"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
