# Steam API: 10 endpoints with pricing and code examples

Call 10 Steam endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`steam/app`](../models/steam/app.md) | Get a Steam game or app by app ID with title, price, discount, release date, developer, publisher, genres, review summary and platform… | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=steam%2Fapp#inspect) |
| [`steam/app-reviews`](../models/steam/app-reviews.md) | Get user reviews for a Steam product with filtering and cursor-based pagination. Returns reviews with author info (playtime, games owned),… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=steam%2Fapp-reviews#inspect) |
| [`steam/browse-games`](../models/steam/browse-games.md) | Free games feed (filter free) or a deal feed (filter discounted, optionally min_discount_percent). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steam%2Fbrowse-games#inspect) |
| [`steam/current-players`](../models/steam/current-players.md) | How many people are playing a game right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steam%2Fcurrent-players#inspect) |
| [`steam/featured`](../models/steam/featured.md) | Get featured, special, trending, and top-selling products from the Steam store. Returns products grouped by category (specials,… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=steam%2Ffeatured#inspect) |
| [`steam/game-news`](../models/steam/game-news.md) | Latest announcements or patch notes for a game. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steam%2Fgame-news#inspect) |
| [`steam/game-prices`](../models/steam/game-prices.md) | Compare prices or discounts for a batch of known appids in one storefront country. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steam%2Fgame-prices#inspect) |
| [`steam/most-played`](../models/steam/most-played.md) | What is being played right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steam%2Fmost-played#inspect) |
| [`steam/search`](../models/steam/search.md) | Search the Steam store by keyword and get games and apps with app ID, title, price, discount, release date and review summary. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=steam%2Fsearch#inspect) |
| [`steam/top-sellers`](../models/steam/top-sellers.md) | Best-selling games this week in a country, with prices. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steam%2Ftop-sellers#inspect) |

## Quick start

[Preview `steam/app` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=steam%2Fapp) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "steam/app", "app_id": 730}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
