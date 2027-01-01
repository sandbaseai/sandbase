# App Store API: 11 endpoints with pricing and code examples

Call 11 App Store endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 1 endpoint with a shared daily allowance](../browse/free-quota.md#quota-app-store) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`app-store/bulk-metrics`](../models/app-store/bulk-metrics.md) | Get keyword and ranking metrics for multiple iOS applications in the US App Store using their numeric Apple IDs. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=app-store%2Fbulk-metrics#inspect) |
| [`app-store/competitors`](../models/app-store/competitors.md) | List competing iOS app IDs and keyword-overlap metrics for a specified application in the US App Store. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=app-store%2Fcompetitors#inspect) |
| [`app-store/developer-apps`](../models/app-store/developer-apps.md) | List all iOS applications associated with a specific developer in a chosen App Store country storefront. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=app-store%2Fdeveloper-apps#inspect) |
| [`app-store/keyword-intersection`](../models/app-store/keyword-intersection.md) | Get shared search keywords and rank positions across multiple iOS apps in the US App Store. Takes 2 to 10 Apple app IDs to find… | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=app-store%2Fkeyword-intersection#inspect) |
| [`app-store/keywords-for-app`](../models/app-store/keywords-for-app.md) | List search keyword rankings for an iOS application in the United States App Store using its numeric app ID or store link. | [$0.017271 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=app-store%2Fkeywords-for-app#inspect) |
| [`app-store/product`](../models/app-store/product.md) | Read an iOS or Mac app's details, version history, ratings, privacy, and related apps. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=app-store%2Fproduct#inspect) |
| [`app-store/reviews`](../models/app-store/reviews.md) | Read Apple App Store reviews for an app in one storefront country, page by page. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=app-store%2Freviews#inspect) |
| [`app-store/search`](../models/app-store/search.md) | Search iPhone, iPad, and Mac apps or developers on the Apple App Store by storefront. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=app-store%2Fsearch#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=app-store%2Fsearch) |
| [`app-store/search-suggestions`](../models/app-store/search-suggestions.md) | Get autocomplete search queries suggested by the App Store for a given text fragment and country. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=app-store%2Fsearch-suggestions#inspect) |
| [`app-store/top-chart`](../models/app-store/top-chart.md) | List top-ranking applications from the App Store by chart type, device, and category. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=app-store%2Ftop-chart#inspect) |
| [`app-store/top-charts`](../models/app-store/top-charts.md) | List top free and premium app rankings from the Apple App Store based on country, platform, and category. Filter results by specific… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=app-store%2Ftop-charts#inspect) |

## Quick start

[Preview `app-store/bulk-metrics` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=app-store%2Fbulk-metrics) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "app-store/bulk-metrics", "app_ids": ["324684580"]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
