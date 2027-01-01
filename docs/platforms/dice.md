# Dice API: 1 endpoints with pricing and code examples

Call 1 Dice endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dice/search`](../models/dice/search.md) | Search tech job postings on Dice by keyword, geographic location, and posting recency. Returns matching job listings with titles,… | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=dice%2Fsearch#inspect) |

## Quick start

[Preview `dice/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dice%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dice/search", "keyword": "data engineer"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
