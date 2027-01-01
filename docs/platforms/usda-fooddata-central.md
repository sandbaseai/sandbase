# USDA FoodData Central API: 5 endpoints with pricing and code examples

Call 5 USDA FoodData Central endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`usda-fooddata/get-food`](../models/usda-fooddata/get-food.md) | After `search_foods` or `search_foods_by_nutrient` returned an FDC id, or when the user pastes a food-details URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usda-fooddata%2Fget-food#inspect) |
| [`usda-fooddata/list-food-categories`](../models/usda-fooddata/list-food-categories.md) | To see how FoodData Central groups foods of a data type, or to resolve a category code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usda-fooddata%2Flist-food-categories#inspect) |
| [`usda-fooddata/list-nutrients`](../models/usda-fooddata/list-nutrients.md) | To find a nutrient id or unit before `search_foods_by_nutrient`, or to see which nutrients the database tracks at all. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usda-fooddata%2Flist-nutrients#inspect) |
| [`usda-fooddata/search-foods`](../models/usda-fooddata/search-foods.md) | Start here to find FDC ids by name, brand, UPC or to enumerate a data type; then call `get_food` for the full record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usda-fooddata%2Fsearch-foods#inspect) |
| [`usda-fooddata/search-foods-by-nutrient`](../models/usda-fooddata/search-foods-by-nutrient.md) | To find which foods have data for a specific nutrient, or the richest sources of it; `get_food` then gives the full record. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=usda-fooddata%2Fsearch-foods-by-nutrient#inspect) |

## Quick start

[Preview `usda-fooddata/get-food` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=usda-fooddata%2Fget-food) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "usda-fooddata/get-food", "fdc_id": 2705709}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
