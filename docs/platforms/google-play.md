# Google Play API: 18 endpoints with pricing and code examples

Call 18 Google Play endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Google Play in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Google%20Play%22) · Add keywords or filter by type and price. No API key required.

[View 1 endpoint with a shared daily allowance](../browse/free-quota.md#quota-google-play) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`google-play/app-data-safety`](../models/google-play/app-data-safety.md) | Get the declared data safety disclosures, privacy policies, and developer contact details for an Android application using its package name. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fapp-data-safety#inspect) |
| [`google-play/app-permissions`](../models/google-play/app-permissions.md) | Look up the permissions requested by any Android app on Google Play using its package name. Returns grouped access categories and a… | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fapp-permissions#inspect) |
| [`google-play/apps`](../models/google-play/apps.md) | Search Google Play apps by keyword or browse categories and top charts, with rating, price and developer. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-play%2Fapps#inspect) |
| [`google-play/autocomplete`](../models/google-play/autocomplete.md) | Get autocomplete query suggestions from the Google Play Store search box based on a partial or full search term. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-play%2Fautocomplete#inspect) |
| [`google-play/book-author`](../models/google-play/book-author.md) | Get profile details, biography, and a catalog of titles for a Google Play Books author using an author ID or profile link. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fbook-author#inspect) |
| [`google-play/book-categories`](../models/google-play/book-categories.md) | List book categories and subcategories on Google Play for a specified country and language. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fbook-categories#inspect) |
| [`google-play/books`](../models/google-play/books.md) | Search Google Play ebooks and audiobooks by keyword or browse categories and charts. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-play%2Fbooks#inspect) |
| [`google-play/bulk-metrics`](../models/google-play/bulk-metrics.md) | Get keyword performance metrics and shared ranking keywords for multiple Google Play apps using package names. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fbulk-metrics#inspect) |
| [`google-play/competitors`](../models/google-play/competitors.md) | List competitor application package IDs and keyword overlap metrics for a specified Android app in the US Google Play store. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fcompetitors#inspect) |
| [`google-play/developer-apps`](../models/google-play/developer-apps.md) | List all Google Play applications released by a specific developer using their numeric developer ID or exact store name. | [$0.003583 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fdeveloper-apps#inspect) |
| [`google-play/games`](../models/google-play/games.md) | Search Google Play games by keyword or browse game categories and top charts. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-play%2Fgames#inspect) |
| [`google-play/keyword-intersection`](../models/google-play/keyword-intersection.md) | List search keywords that multiple Android apps rank for simultaneously in the US Google Play store. Provide between two and ten package… | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fkeyword-intersection#inspect) |
| [`google-play/keywords-for-app`](../models/google-play/keywords-for-app.md) | Get search keyword rankings for an Android application in the Google Play US store using its package name or store URL. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fkeywords-for-app#inspect) |
| [`google-play/movies`](../models/google-play/movies.md) | Search or browse movies, TV shows, episodes, categories, and charts on Google Play. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-play%2Fmovies#inspect) |
| [`google-play/product`](../models/google-play/product.md) | Details of a Google Play app, game, ebook, audiobook or movie by product ID: rating, downloads, price, developer and description. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-play%2Fproduct#inspect) |
| [`google-play/reviews`](../models/google-play/reviews.md) | Get Google Play reviews for a product with rating, sort, platform, and paging. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=google-play%2Freviews#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=google-play%2Freviews) |
| [`google-play/search-suggest`](../models/google-play/search-suggest.md) | Get autocomplete suggestions and search rankings from the Google Play search box for a partial query. Returns suggested search terms for… | [$0.011 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fsearch-suggest#inspect) |
| [`google-play/similar-apps`](../models/google-play/similar-apps.md) | List applications that Google Play suggests as similar to a given Android app package. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-play%2Fsimilar-apps#inspect) |

## Quick start

[Preview `google-play/app-data-safety` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=google-play%2Fapp-data-safety) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-play/app-data-safety", "app_id": "com.whatsapp"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
