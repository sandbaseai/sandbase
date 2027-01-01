# Australian Food Database API: 6 endpoints with pricing and code examples

Call 6 Australian Food Database endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`afcd-foodstandards-gov-au/foods-by-nutrient`](../models/afcd-foodstandards-gov-au/foods-by-nutrient.md) | Get food nutrient concentrations per 100g from the AFCD by nutrient ID. Filter results by food group, sub-group, or keyword, and sort by… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=afcd-foodstandards-gov-au%2Ffoods-by-nutrient#inspect) |
| [`afcd-foodstandards-gov-au/get-food`](../models/afcd-foodstandards-gov-au/get-food.md) | After search_foods, list_foods_in_group or foods_by_nutrient returned a pfk, or when the user pastes an AFCD food URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=afcd-foodstandards-gov-au%2Fget-food#inspect) |
| [`afcd-foodstandards-gov-au/list-food-groups`](../models/afcd-foodstandards-gov-au/list-food-groups.md) | List all AFCD primary food groups and nested sub-groups with their identifiers, names, and total item counts. No query parameters are… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=afcd-foodstandards-gov-au%2Flist-food-groups#inspect) |
| [`afcd-foodstandards-gov-au/list-foods-in-group`](../models/afcd-foodstandards-gov-au/list-foods-in-group.md) | List all food items and metadata in an AFCD sub food group by providing a food group ID and sub food group ID, with pagination options. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=afcd-foodstandards-gov-au%2Flist-foods-in-group#inspect) |
| [`afcd-foodstandards-gov-au/list-nutrients`](../models/afcd-foodstandards-gov-au/list-nutrients.md) | List AFCD nutrient IDs, categories, measurement units, and analytical definitions. Filter the 266 tracked nutrients by category ID or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=afcd-foodstandards-gov-au%2Flist-nutrients#inspect) |
| [`afcd-foodstandards-gov-au/search-foods`](../models/afcd-foodstandards-gov-au/search-foods.md) | Search Australian foods by query text, letter, or food group ID. Get matching food records with Public Food Keys and classification codes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=afcd-foodstandards-gov-au%2Fsearch-foods#inspect) |

## Quick start

[Preview `afcd-foodstandards-gov-au/foods-by-nutrient` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=afcd-foodstandards-gov-au%2Ffoods-by-nutrient) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "afcd-foodstandards-gov-au/foods-by-nutrient", "nutrient_id": "FE"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
