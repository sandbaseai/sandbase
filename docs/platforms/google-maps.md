# Google Maps API: 14 endpoints with pricing and code examples

Call 14 Google Maps endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`google-maps/autocomplete`](../models/google-maps/autocomplete.md) | Get Google Maps search box suggestions for a partial query near a location, with place names, addresses and place IDs. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Fautocomplete#inspect) |
| [`google-maps/contributor-reviews`](../models/google-maps/contributor-reviews.md) | Get up to 200 reviews written by one Google Maps contributor. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Fcontributor-reviews#inspect) |
| [`google-maps/directions`](../models/google-maps/directions.md) | Get Google Maps directions between two places by car, transit, walking, cycling or flight, with routes, distance, duration and… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Fdirections#inspect) |
| [`google-maps/order-providers`](../models/google-maps/order-providers.md) | Get online delivery and pickup ordering options for Google Maps locations using a Knowledge Graph ID. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Forder-providers#inspect) |
| [`google-maps/photo-metadata`](../models/google-maps/photo-metadata.md) | Contributor, place, coordinates, type and date of one Google Maps photo by its data ID. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Fphoto-metadata#inspect) |
| [`google-maps/photos`](../models/google-maps/photos.md) | Get photos of a Google Maps place by data ID, with image URLs, categories and paging. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Fphotos#inspect) |
| [`google-maps/place-menu`](../models/google-maps/place-menu.md) | Retrieve full restaurant menus, categories, dish descriptions, prices, and photo highlights using a Google place menu token. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Fplace-menu#inspect) |
| [`google-maps/posts`](../models/google-maps/posts.md) | Get the owner posts and updates published on a Google Maps place by data ID, with text, images, date and links. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Fposts#inspect) |
| [`google-maps/reviews`](../models/google-maps/reviews.md) | Get Google Maps reviews for one place with sorting, filtering, and paging. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Freviews#inspect) |
| [`google-maps/reviews-profile`](../models/google-maps/reviews-profile.md) | Retrieve comprehensive business details, ratings, review summaries, and preview reviews from a Google Maps place URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-maps%2Freviews-profile#inspect) |
| [`google-maps/search`](../models/google-maps/search.md) | Search places on Google Maps by keyword around a location, with name, rating, reviews, address, hours, phone, website, GPS coordinates and… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Fsearch#inspect) |
| [`google-maps/search-nearby`](../models/google-maps/search-nearby.md) | Search for places around an exact latitude and longitude on Google Maps. Returns up to 20 matching locations with contact details,… | [variable (reference: $0.0013)](https://sandbaseai.github.io/cli/?model=google-maps%2Fsearch-nearby#inspect) |
| [`google-maps/table-reservation`](../models/google-maps/table-reservation.md) | Retrieve dining reservation time slots, party size options, and booking links for venues on Google Maps using a reservation token. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Ftable-reservation#inspect) |
| [`google-maps/traffic`](../models/google-maps/traffic.md) | List real-time road incidents such as crashes, road closures, and construction zones within a specified geographic bounding box on Google… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-maps%2Ftraffic#inspect) |

## Quick start

[Preview `google-maps/autocomplete` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=google-maps%2Fautocomplete) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-maps/autocomplete", "q": "coffee", "ll": "@30.2672,-97.7431,14z"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
