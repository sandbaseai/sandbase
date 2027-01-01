# RIVM NEVO-online API: 4 endpoints with pricing and code examples

Call 4 RIVM NEVO-online endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nevo-online-rivm-nl/get-food`](../models/nevo-online-rivm-nl/get-food.md) | After search_foods returned a NEVO code, or when the code is known. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nevo-online-rivm-nl%2Fget-food#inspect) |
| [`nevo-online-rivm-nl/list-food-groups`](../models/nevo-online-rivm-nl/list-food-groups.md) | To find the exact food_group value for search_foods. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nevo-online-rivm-nl%2Flist-food-groups#inspect) |
| [`nevo-online-rivm-nl/list-nutrients`](../models/nevo-online-rivm-nl/list-nutrients.md) | To find nutrient tags for search_foods or compare_foods. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nevo-online-rivm-nl%2Flist-nutrients#inspect) |
| [`nevo-online-rivm-nl/search-foods`](../models/nevo-online-rivm-nl/search-foods.md) | Start here to find a NEVO code by food name or to list the foods of a group; pass the code to get_food for the full nutrient table or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nevo-online-rivm-nl%2Fsearch-foods#inspect) |

## Quick start

[Preview `nevo-online-rivm-nl/get-food` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nevo-online-rivm-nl%2Fget-food) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nevo-online-rivm-nl/get-food", "nevo_code": 10}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
