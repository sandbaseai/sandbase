# LowEndTalk API: 4 endpoints with pricing and code examples

Call 4 LowEndTalk endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lowendtalk/category-posts`](../models/lowendtalk/category-posts.md) | List recent discussions from a specific LowEndTalk category slug. Returns opening post contents, author usernames, timestamps, and… | [$0.001188–$0.00594 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=lowendtalk%2Fcategory-posts#inspect) |
| [`lowendtalk/comments`](../models/lowendtalk/comments.md) | List comments from a LowEndTalk discussion using a thread link or discussion ID. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lowendtalk%2Fcomments#inspect) |
| [`lowendtalk/latest-posts`](../models/lowendtalk/latest-posts.md) | List recent discussions from LowEndTalk with opening post text, categories, and author details using optional pagination tokens. | [$0.001188–$0.00594 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=lowendtalk%2Flatest-posts#inspect) |
| [`lowendtalk/post-detail`](../models/lowendtalk/post-detail.md) | Get the title, opening post content, author, and timestamp of a LowEndTalk discussion by URL or discussion ID. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=lowendtalk%2Fpost-detail#inspect) |

## Quick start

[Preview `lowendtalk/category-posts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lowendtalk%2Fcategory-posts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lowendtalk/category-posts", "category": "offers"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
