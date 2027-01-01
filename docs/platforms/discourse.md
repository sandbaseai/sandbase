# Discourse API: 3 endpoints with pricing and code examples

Call 3 Discourse endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`discourse/latest-topics`](../models/discourse/latest-topics.md) | List the latest active public topics from developer and AI Discourse forums with engagement metrics and category tags. Accepts an optional… | [$0.014395 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=discourse%2Flatest-topics#inspect) |
| [`discourse/search-posts`](../models/discourse/search-posts.md) | Search public forum posts and replies across supported Discourse communities using full-text keywords. | [$0.013209 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=discourse%2Fsearch-posts#inspect) |
| [`discourse/topic-detail`](../models/discourse/topic-detail.md) | Get posts and thread metrics from a forum topic using a topic URL or numeric topic identifier. | [$0.005041 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=discourse%2Ftopic-detail#inspect) |

## Quick start

[Preview `discourse/latest-topics` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=discourse%2Flatest-topics) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discourse/latest-topics"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
