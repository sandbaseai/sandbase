# Lobsters API: 9 endpoints with pricing and code examples

Call 9 Lobsters endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lobsters/active-stories`](../models/lobsters/active-stories.md) | List active stories from Lobsters sorted by recent comments. Accepts an optional pagination token to retrieve subsequent pages. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Factive-stories#inspect) |
| [`lobsters/comments`](../models/lobsters/comments.md) | Get all comments from a Lobsters story in page order using a story URL or short code. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Fcomments#inspect) |
| [`lobsters/domain-stories`](../models/lobsters/domain-stories.md) | List Lobsters stories linking to a specific web domain, ordered from newest to oldest. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Fdomain-stories#inspect) |
| [`lobsters/latest-posts`](../models/lobsters/latest-posts.md) | List recent story submissions from the Lobsters newest feed in chronological site order using optional pagination tokens. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Flatest-posts#inspect) |
| [`lobsters/post-detail`](../models/lobsters/post-detail.md) | Get metadata, scores, tags, and external links for a single Lobsters story using its URL or short code. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Fpost-detail#inspect) |
| [`lobsters/profile`](../models/lobsters/profile.md) | Get public profile information for a Lobsters user using their username or profile URL. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Fprofile#inspect) |
| [`lobsters/tag-posts`](../models/lobsters/tag-posts.md) | List stories from Lobsters assigned to a specific tag in site display order. Requires a tag name and supports pagination tokens for… | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Ftag-posts#inspect) |
| [`lobsters/tags`](../models/lobsters/tags.md) | List all topic tags on Lobsters with metadata including descriptions, categories, and permission flags. An optional limit parameter… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Ftags#inspect) |
| [`lobsters/trending`](../models/lobsters/trending.md) | List hot stories from the Lobsters front page in current site order using an optional pagination token. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lobsters%2Ftrending#inspect) |

## Quick start

[Preview `lobsters/active-stories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lobsters%2Factive-stories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lobsters/active-stories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
