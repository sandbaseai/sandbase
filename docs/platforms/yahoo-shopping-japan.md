# Yahoo! Shopping Japan API: 1 endpoints with pricing and code examples

Call 1 Yahoo! Shopping Japan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`shopping-yahoo-co-jp/search`](../models/shopping-yahoo-co-jp/search.md) | To find products, compare prices or check availability on Yahoo! | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=shopping-yahoo-co-jp%2Fsearch#inspect) |

## Quick start

[Preview `shopping-yahoo-co-jp/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=shopping-yahoo-co-jp%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "shopping-yahoo-co-jp/search", "query": "ロードバイク"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
