# Google News API: 10 endpoints with pricing and code examples

Call 10 Google News endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`google-news/article-link`](../models/google-news/article-link.md) | Look up the original news website link and domain behind a Google News article URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Farticle-link#inspect) |
| [`google-news/breaking-news`](../models/google-news/breaking-news.md) | List breaking news articles across multiple topics combined into a single chronological feed. Filter results by edition country, language,… | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Fbreaking-news#inspect) |
| [`google-news/editions`](../models/google-news/editions.md) | List supported country and language edition pairs alongside available topics for Google News. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Feditions#inspect) |
| [`google-news/entity-news`](../models/google-news/entity-news.md) | List Google News articles about a specific person, company, or location using a Google entity ID. Filter stories by country edition and… | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Fentity-news#inspect) |
| [`google-news/local-news`](../models/google-news/local-news.md) | List local news stories from Google News for a specific city, state, or region. It takes a location name along with optional country and… | [$0.024 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Flocal-news#inspect) |
| [`google-news/publication-news`](../models/google-news/publication-news.md) | List recent news articles from a specific media domain, filtered by keyword, edition, and time window. | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Fpublication-news#inspect) |
| [`google-news/story-coverage`](../models/google-news/story-coverage.md) | List news articles from multiple media outlets covering a specific story using its story identifier or link. | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Fstory-coverage#inspect) |
| [`google-news/top-headlines`](../models/google-news/top-headlines.md) | List current top stories from the Google News home page for a designated country and language edition. | [$0.009584 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Ftop-headlines#inspect) |
| [`google-news/topic-sections`](../models/google-news/topic-sections.md) | List the sections available under a specific Google News topic. Provide either a standard topic name or a unique topic identifier along… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Ftopic-sections#inspect) |
| [`google-news/topics`](../models/google-news/topics.md) | Lists the active news sections, standard topic categories, and featured story identifiers from a specific Google News home page edition. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=google-news%2Ftopics#inspect) |

## Quick start

[Preview `google-news/article-link` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=google-news%2Farticle-link) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-news/article-link", "url": "https://news.google.com/rss/articles/CBMiW0FVX3lxTE8wZHBrOUdJQzVLMUVaY1JXUm1nLUhvZGhTdmNuM09kUUFsbDFOZlhmQXB0bHRJNUx2VUtzNkZSeWZoaWVoWGNFT2p2azhNWXpPUFdHUmdVNlpXb2c"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
