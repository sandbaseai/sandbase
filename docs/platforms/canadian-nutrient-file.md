# Canadian Nutrient File API: 5 endpoints with pricing and code examples

Call 5 Canadian Nutrient File endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`food-nutrition-canada-ca/get-food`](../models/food-nutrition-canada-ca/get-food.md) | After `search_foods` or `search_foods_by_nutrient` returned a food code, or when the user pastes a food-nutrition.canada.ca… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=food-nutrition-canada-ca%2Fget-food#inspect) |
| [`food-nutrition-canada-ca/list-food-groups`](../models/food-nutrition-canada-ca/list-food-groups.md) | To pick a `food_group_id` before `search_foods_by_nutrient`, or to list the CNF food groups. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=food-nutrition-canada-ca%2Flist-food-groups#inspect) |
| [`food-nutrition-canada-ca/list-nutrients`](../models/food-nutrition-canada-ca/list-nutrients.md) | To pick `nutrient_ids` for `get_food` or the `nutrient_id` for `search_foods_by_nutrient`, or to decode unit, group and source codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=food-nutrition-canada-ca%2Flist-nutrients#inspect) |
| [`food-nutrition-canada-ca/search-foods`](../models/food-nutrition-canada-ca/search-foods.md) | Start here to find CNF food codes by name, in English or French; then call `get_food` for nutrients and measures. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=food-nutrition-canada-ca%2Fsearch-foods#inspect) |
| [`food-nutrition-canada-ca/search-foods-by-nutrient`](../models/food-nutrition-canada-ca/search-foods-by-nutrient.md) | To compare foods on one nutrient ('protein across cheeses': nutrient 203, food group 1), or to list the foods of a food group ranked by a… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=food-nutrition-canada-ca%2Fsearch-foods-by-nutrient#inspect) |

## Quick start

[Preview `food-nutrition-canada-ca/get-food` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=food-nutrition-canada-ca%2Fget-food) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "food-nutrition-canada-ca/get-food", "food_code": 61}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
