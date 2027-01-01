# MDPI API: 2 endpoints with pricing and code examples

Call 2 MDPI endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`mdpi/get-article`](../models/mdpi/get-article.md) | When a user pastes an MDPI article link or DOI, or needs an MDPI paper's full text, figure image URLs and captions, reuse license, or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mdpi%2Fget-article#inspect) |
| [`mdpi/search-articles`](../models/mdpi/search-articles.md) | To find MDPI papers on a topic or list recent articles in one MDPI journal before reading one with get_article. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=mdpi%2Fsearch-articles#inspect) |

## Quick start

[Preview `mdpi/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=mdpi%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mdpi/get-article", "doi": "10.3390/app13053271"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
