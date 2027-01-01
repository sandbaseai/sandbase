# Medium API: 15 endpoints with pricing and code examples

Call 15 Medium endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`medium/article-detail`](../models/medium/article-detail.md) | Retrieve full article text, metadata, author details, and engagement counts for a single Medium story using its URL or story ID. | [$0.002374 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Farticle-detail#inspect) |
| [`medium/comments`](../models/medium/comments.md) | Get up to 25 reader responses and engagement metrics for a Medium story using its URL or story ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Fcomments#inspect) |
| [`medium/followers`](../models/medium/followers.md) | List accounts that follow a specified Medium author or publication using their username or profile URL. | [$0.009291 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Ffollowers#inspect) |
| [`medium/following`](../models/medium/following.md) | List the accounts that a specific Medium author follows using their username or profile link. | [$0.009291 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Ffollowing#inspect) |
| [`medium/profile`](../models/medium/profile.md) | Look up public profile details for a Medium user using their username or profile link. | [$0.002374 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Fprofile#inspect) |
| [`medium/publication`](../models/medium/publication.md) | Retrieve articles from a specified Medium publication using its slug or URL. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=medium%2Fpublication#inspect) |
| [`medium/publication-info`](../models/medium/publication-info.md) | Get profile and metadata for a Medium publication using its slug, URL, or custom domain. Returns details such as subscriber counts,… | [$0.009 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Fpublication-info#inspect) |
| [`medium/publication-search`](../models/medium/publication-search.md) | Search Medium publications by keyword and retrieve matching publication profiles, subscriber counts, and identifiers. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Fpublication-search#inspect) |
| [`medium/related-tags`](../models/medium/related-tags.md) | List topics related to a specific Medium tag along with follower counts and post totals. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Frelated-tags#inspect) |
| [`medium/search`](../models/medium/search.md) | Search Medium stories matching a keyword and retrieve article metadata including titles, excerpts, authors, and engagement counts. | [$0.023876 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Fsearch#inspect) |
| [`medium/tag`](../models/medium/tag.md) | List articles categorized under a specific Medium topic tag. Provide a tag slug to retrieve article titles, excerpts, author details, and… | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=medium%2Ftag#inspect) |
| [`medium/tag-info`](../models/medium/tag-info.md) | Look up follower and post counts for a specific Medium topic using its tag slug or URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Ftag-info#inspect) |
| [`medium/tag-search`](../models/medium/tag-search.md) | Search Medium topics and tags matching a keyword query. Returns matching topic records with their follower counts, post counts, and URL… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Ftag-search#inspect) |
| [`medium/user-posts`](../models/medium/user-posts.md) | List articles posted by a specific Medium user along with engagement counts and body text using their username or profile URL. | [$0.002084–$0.006252 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=medium%2Fuser-posts#inspect) |
| [`medium/user-search`](../models/medium/user-search.md) | Search for Medium authors matching a query keyword. Returns author profiles with follower counts, biographies, and usernames. | [$0.003708 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=medium%2Fuser-search#inspect) |

## Quick start

[Preview `medium/article-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=medium%2Farticle-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "medium/article-detail", "url": "62edea66ffa4"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
