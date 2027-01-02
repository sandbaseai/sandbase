# arXiv API: 4 endpoints with pricing and code examples

Call 4 arXiv endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

Also listed under · 更多同名条目 · [Arxiv (1)](arxiv.md)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`arxiv/category-taxonomy`](../models/arxiv/category-taxonomy.md) | Browse the full arXiv category taxonomy organized by discipline groups. Each group contains categories with their ID, name, and… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=arxiv%2Fcategory-taxonomy#inspect) |
| [`arxiv/count-papers-by-comment`](../models/arxiv/count-papers-by-comment.md) | Searches arXiv for papers matching a keyword query that were originally announced in a given calendar month and whose author comments… | [$0.09 per call](https://sandbaseai.github.io/cli/?model=arxiv%2Fcount-papers-by-comment#inspect) |
| [`arxiv/paper`](../models/arxiv/paper.md) | Fetch detailed metadata for a specific paper by its arXiv ID. Returns title, authors, abstract, categories, publication dates, PDF and… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=arxiv%2Fpaper#inspect) |
| [`arxiv/search-papers`](../models/arxiv/search-papers.md) | Full-text search over arXiv papers using keyword, author, title, and category filters combined with AND logic. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=arxiv%2Fsearch-papers#inspect) |

## Quick start

[Preview `arxiv/category-taxonomy` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=arxiv%2Fcategory-taxonomy) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "arxiv/category-taxonomy", "group": "Computer Science"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
