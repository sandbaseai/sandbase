# Rakuten Ichiba API: 1 endpoints with pricing and code examples

Call 1 Rakuten Ichiba endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`rakuten-jp/search`](../models/rakuten-jp/search.md) | Search Rakuten Ichiba, Japan's largest online mall, by keyword or JAN code: products with tax-included yen price and price range across… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=rakuten-jp%2Fsearch#inspect) |

## Quick start

[Preview `rakuten-jp/search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=rakuten-jp%2Fsearch) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "rakuten-jp/search", "q": "ロードバイク"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
