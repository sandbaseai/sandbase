# Hupu API: 3 endpoints with pricing and code examples

Call 3 Hupu endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`hupu/board-threads`](../models/hupu/board-threads.md) | List discussion threads from a designated Hupu board using its board slug or link. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=hupu%2Fboard-threads#inspect) |
| [`hupu/thread-detail`](../models/hupu/thread-detail.md) | Get content, author information, and engagement statistics for a single Hupu forum thread using its URL or thread ID. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=hupu%2Fthread-detail#inspect) |
| [`hupu/thread-replies`](../models/hupu/thread-replies.md) | List paginated replies from a specific Hupu forum thread using its URL or thread ID. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=hupu%2Fthread-replies#inspect) |

## Quick start

[Preview `hupu/board-threads` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=hupu%2Fboard-threads) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "hupu/board-threads", "board_slug": "topic-daily-hot"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
