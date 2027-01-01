# Wongnai API: 9 endpoints with pricing and code examples

Call 9 Wongnai endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`wongnai/categories`](../models/wongnai/categories.md) | Search Wongnai restaurant categories, hierarchy groups, localized Thai and English names, and active business counts by optional query… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Fcategories#inspect) |
| [`wongnai/menu-item`](../models/wongnai/menu-item.md) | For the detail of a dish whose `id` came from restaurant_menu or restaurant (`favourite_menus`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Fmenu-item#inspect) |
| [`wongnai/regions`](../models/wongnai/regions.md) | List Thai provinces, cities, districts, and region IDs with coordinates and venue counts. Filter by city slug or search query in Thai and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Fregions#inspect) |
| [`wongnai/restaurant`](../models/wongnai/restaurant.md) | After search_restaurants, for the full profile of one restaurant. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Frestaurant#inspect) |
| [`wongnai/restaurant-menu`](../models/wongnai/restaurant-menu.md) | For current menu prices and menu photos of a restaurant found with search_restaurants. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Frestaurant-menu#inspect) |
| [`wongnai/restaurant-photos`](../models/wongnai/restaurant-photos.md) | For dish and venue photos with dates for a restaurant found with search_restaurants; restaurant_menu covers menu/price-board photos… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Frestaurant-photos#inspect) |
| [`wongnai/restaurant-reviews`](../models/wongnai/restaurant-reviews.md) | For review texts and dates of a restaurant found with search_restaurants. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Frestaurant-reviews#inspect) |
| [`wongnai/search-restaurants`](../models/wongnai/search-restaurants.md) | Start here to find restaurants in a Thai city (Bangkok 1 or 9681, Chiang Mai 373, Phuket 843; see regions) and get the `public_id` that… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Fsearch-restaurants#inspect) |
| [`wongnai/suggest`](../models/wongnai/suggest.md) | Before search_restaurants when the exact Thai keyword or category is unknown. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=wongnai%2Fsuggest#inspect) |

## Quick start

[Preview `wongnai/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=wongnai%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "wongnai/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
