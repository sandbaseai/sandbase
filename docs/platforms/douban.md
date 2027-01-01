# Douban API: 14 endpoints with pricing and code examples

Call 14 Douban endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 1 endpoint with a shared daily allowance](../browse/free-quota.md#quota-douban) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`douban/celebrity-detail`](../models/douban/celebrity-detail.md) | Get profile details for a Douban film celebrity using their numeric ID or profile URL. | [$0.005396 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=douban%2Fcelebrity-detail#inspect) |
| [`douban/group-info`](../models/douban/group-info.md) | Retrieve public profile information, community metrics, and metadata for a Douban group using its numeric ID or web URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=douban%2Fgroup-info#inspect) |
| [`douban/group-topic`](../models/douban/group-topic.md) | Fetch content, metadata, and reader replies for a specific Douban group topic using its webpage URL. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=douban%2Fgroup-topic#inspect) |
| [`douban/group-topics`](../models/douban/group-topics.md) | List topics from a Douban group sorted by newest activity, with pinned topics at the top of the first page. | [$0.043188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=douban%2Fgroup-topics#inspect) |
| [`douban/movie-comments`](../models/douban/movie-comments.md) | Short comments (one-line reviews) on a Douban movie or TV subject with rating, user and location, sorted by time or score. | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=douban%2Fmovie-comments#inspect) |
| [`douban/movie-review-detail`](../models/douban/movie-review-detail.md) | Get a single Douban long-form review by its review ID. Use it to inspect a known review after discovering it in a subject's review list. | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=douban%2Fmovie-review-detail#inspect) |
| [`douban/movie-reviews`](../models/douban/movie-reviews.md) | Get paginated Douban long-form reviews for a movie or TV subject, ordered by time or popularity. Use it to browse in-depth audience… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=douban%2Fmovie-reviews#inspect) |
| [`douban/recent-hot-movie`](../models/douban/recent-hot-movie.md) | Get a paginated list of movies currently featured in Douban's recent-hot collection. Use it to discover popular movie titles and continue… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=douban%2Frecent-hot-movie#inspect) |
| [`douban/recent-hot-tv`](../models/douban/recent-hot-tv.md) | Get a paginated list of TV titles currently featured in Douban's recent-hot collection. Use it to discover popular series and continue… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=douban%2Frecent-hot-tv#inspect) |
| [`douban/search`](../models/douban/search.md) | Search for Douban media items including movies, books, and music by keyword and category filters. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=douban%2Fsearch#inspect) |
| [`douban/subject-collection`](../models/douban/subject-collection.md) | Retrieve ranked entries from official Douban charts and collections using a collection identifier. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=douban%2Fsubject-collection#inspect) |
| [`douban/subject-detail`](../models/douban/subject-detail.md) | Get the public detail page data for a Douban movie or TV subject by subject ID. Use it to inspect a known title before requesting its… | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=douban%2Fsubject-detail#inspect) |
| [`douban/user-info`](../models/douban/user-info.md) | Look up public profile information for a Douban account using a profile URL, custom username, or numeric user ID. | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=douban%2Fuser-info#inspect) |
| [`douban/weekly-reputation-chart`](../models/douban/weekly-reputation-chart.md) | List ranked films from Douban's current weekly movie reputation chart alongside the chart release date. Takes no input parameters. | [$0.014286 per call](https://sandbaseai.github.io/cli/?model=douban%2Fweekly-reputation-chart#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=douban%2Fweekly-reputation-chart) |

## Quick start

[Preview `douban/celebrity-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=douban%2Fcelebrity-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "douban/celebrity-detail", "url": "1054521"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
