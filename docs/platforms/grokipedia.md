# Grokipedia API: 1 endpoints with pricing and code examples

Call 1 Grokipedia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`grokipedia/article`](../models/grokipedia/article.md) | Retrieve full text, table of contents, internal links, and external references for a Grokipedia page using its URL. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=grokipedia%2Farticle#inspect) |

## Quick start

[Preview `grokipedia/article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=grokipedia%2Farticle) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "grokipedia/article", "url": "https://grokipedia.com/page/Mount_Everest"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
