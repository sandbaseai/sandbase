# Arxiv API: 1 endpoints with pricing and code examples

Call 1 Arxiv endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

Also listed under · 更多同名条目 · [arXiv (4)](arxiv-2.md)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`arxiv/category-papers`](../models/arxiv/category-papers.md) | List newly submitted research papers from a specified arXiv subject category. Returns article titles, abstracts, authors, category… | [$0.027604 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=arxiv%2Fcategory-papers#inspect) |

## Quick start

[Preview `arxiv/category-papers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=arxiv%2Fcategory-papers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "arxiv/category-papers", "category": "cs.AI"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
