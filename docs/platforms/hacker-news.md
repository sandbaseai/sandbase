# Hacker News API: 14 endpoints with pricing and code examples

Call 14 Hacker News endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hacker-news/ask-stories`](../models/hacker-news/ask-stories.md) | List the newest Ask HN submissions from Hacker News with engagement metrics and author details. | [$0.00625 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=hacker-news%2Fask-stories#inspect) |
| [`hacker-news/front-page`](../models/hacker-news/front-page.md) | List the stories currently ranked on the Hacker News front page along with their scores, submission URLs, and comment counts. Accepts an… | [$0.008166 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=hacker-news%2Ffront-page#inspect) |
| [`hacker-news/profile`](../models/hacker-news/profile.md) | Get a Hacker News user's public profile by username - karma, bio, and account details as clean JSON. | [variable (reference: $0.0015)](https://sandbaseai.github.io/cli/?model=hacker-news%2Fprofile#inspect) |
| [`hacker-news/search`](../models/hacker-news/search.md) | Search Hacker News by keyword - matching stories with title, link, author, points, and comment count as clean JSON. | [variable (reference: $0.0015)](https://sandbaseai.github.io/cli/?model=hacker-news%2Fsearch#inspect) |
| [`hacker-news/show-stories`](../models/hacker-news/show-stories.md) | List the newest Show HN posts on Hacker News with ranks, vote counts, links, and submission details using cursor-based pagination. | [$0.00625 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=hacker-news%2Fshow-stories#inspect) |
| [`hacker-news/story`](../models/hacker-news/story.md) | Get a Hacker News story by id - title, link, author, points, and comment count as clean JSON. | [variable (reference: $0.0015)](https://sandbaseai.github.io/cli/?model=hacker-news%2Fstory#inspect) |
| [`hacker-news/story-comments`](../models/hacker-news/story-comments.md) | List the comments on a Hacker News story by id - text, author, and timestamp as clean JSON. | [variable (reference: $0.0015)](https://sandbaseai.github.io/cli/?model=hacker-news%2Fstory-comments#inspect) |
| [`news-ycombinator/get-comments`](../models/news-ycombinator/get-comments.md) | Read a discussion. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=news-ycombinator%2Fget-comments#inspect) |
| [`news-ycombinator/get-item`](../models/news-ycombinator/get-item.md) | Details or freshest score/flags of one known item; follow `kids` or `parent` for thread navigation. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=news-ycombinator%2Fget-item#inspect) |
| [`news-ycombinator/get-user`](../models/news-ycombinator/get-user.md) | Who a username is and what they submitted; pass ids to get_item, or use search with `author` for their stories/comments with text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=news-ycombinator%2Fget-user#inspect) |
| [`news-ycombinator/hiring-jobs`](../models/news-ycombinator/hiring-jobs.md) | Find jobs posted on Hacker News for a month, filter them by keyword (stack, city, company) or remote. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=news-ycombinator%2Fhiring-jobs#inspect) |
| [`news-ycombinator/hiring-threads`](../models/news-ycombinator/hiring-threads.md) | Find the thread id for a month, or list past hiring threads. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=news-ycombinator%2Fhiring-threads#inspect) |
| [`news-ycombinator/list-feed`](../models/news-ycombinator/list-feed.md) | What is on Hacker News right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=news-ycombinator%2Flist-feed#inspect) |
| [`news-ycombinator/search`](../models/news-ycombinator/search.md) | Find stories or comments by keyword, author, story or date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=news-ycombinator%2Fsearch#inspect) |

## Quick start

[Preview `hacker-news/ask-stories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hacker-news%2Fask-stories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hacker-news/ask-stories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
