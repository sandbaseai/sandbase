# PTT API: 6 endpoints with pricing and code examples

Call 6 PTT endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ptt/board-categories`](../models/ptt/board-categories.md) | List one level of PTT's board directory hierarchy, starting at the root level or inside a specified folder. Input an optional folder… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ptt%2Fboard-categories#inspect) |
| [`ptt/board-posts`](../models/ptt/board-posts.md) | List posts from a specified PTT board in reverse chronological order. It takes a board name or link and returns post metadata including… | [$0.019188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ptt%2Fboard-posts#inspect) |
| [`ptt/comments`](../models/ptt/comments.md) | List comments on a specific PTT post in floor order. Filter entries by sentiment category or specific author username. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ptt%2Fcomments#inspect) |
| [`ptt/hot-boards`](../models/ptt/hot-boards.md) | List PTT boards with the highest current user activity, sorted by active online count. Filter results by category or keywords matching… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ptt%2Fhot-boards#inspect) |
| [`ptt/post-detail`](../models/ptt/post-detail.md) | Get the full text, interaction scores, and complete comment thread for a specific PTT post using its URL. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ptt%2Fpost-detail#inspect) |
| [`ptt/search`](../models/ptt/search.md) | Search for posts within a specified PTT board using title keywords or platform operators. | [$0.019188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=ptt%2Fsearch#inspect) |

## Quick start

[Preview `ptt/board-categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ptt%2Fboard-categories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ptt/board-categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
