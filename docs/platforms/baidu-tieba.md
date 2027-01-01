# Baidu Tieba API: 4 endpoints with pricing and code examples

Call 4 Baidu Tieba endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tieba/comments`](../models/tieba/comments.md) | Retrieve content and floor-level replies from a Baidu Tieba thread using a post ID or URL. | [$0.024063 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=tieba%2Fcomments#inspect) |
| [`tieba/forum-posts`](../models/tieba/forum-posts.md) | List posts from a specific Baidu Tieba forum sorted by latest reply, newest thread, or featured status. | [$0.063063 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=tieba%2Fforum-posts#inspect) |
| [`tieba/hot-list`](../models/tieba/hot-list.md) | List ranked topics from Baidu Tieba's public Hot Discussion List, including discussion popularity metrics and original thread links… | [$0.042857 per call](https://sandbaseai.github.io/cli/?model=tieba%2Fhot-list#inspect) |
| [`tieba/search`](../models/tieba/search.md) | Search posts across Baidu Tieba by keyword with optional forum and sorting filters. Returns post titles, text excerpts, author details,… | [$0.042063 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=tieba%2Fsearch#inspect) |

## Quick start

[Preview `tieba/comments` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tieba%2Fcomments) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tieba/comments", "post_id": "10707741591"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
