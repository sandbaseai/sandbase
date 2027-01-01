# Crypto News API: 2 endpoints with pricing and code examples

Call 2 Crypto News endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`crypto-news/feed`](../models/crypto-news/feed.md) | List cryptocurrency news articles filtered by specific crypto projects or media outlets. | [$0.007209–$0.021627 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=crypto-news%2Ffeed#inspect) |
| [`crypto-news/search`](../models/crypto-news/search.md) | Search cryptocurrency news articles by keyword, ordered from newest to oldest. Returns headlines, summaries, URLs, timestamps, and source… | [$0.007209–$0.036045 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=crypto-news%2Fsearch#inspect) |

## Quick start

[Preview `crypto-news/feed` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=crypto-news%2Ffeed) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "crypto-news/feed"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
