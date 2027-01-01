# Kirkus Reviews API: 8 endpoints with pricing and code examples

Call 8 Kirkus Reviews endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`kirkusreviews/get-article`](../models/kirkusreviews/get-article.md) | Read a Kirkus news, awards, interview or feature article from a pasted /news-and-features/articles/ link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kirkusreviews%2Fget-article#inspect) |
| [`kirkusreviews/get-author`](../models/kirkusreviews/get-author.md) | Every Kirkus review of one author's books. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kirkusreviews%2Fget-author#inspect) |
| [`kirkusreviews/get-book-list`](../models/kirkusreviews/get-book-list.md) | Read a Kirkus list such as Best True Crime of 2026. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kirkusreviews%2Fget-book-list#inspect) |
| [`kirkusreviews/get-review`](../models/kirkusreviews/get-review.md) | Read what Kirkus said about a book, whether it was starred, or its publication details. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kirkusreviews%2Fget-review#inspect) |
| [`kirkusreviews/list-best-books`](../models/kirkusreviews/list-best-books.md) | Which books Kirkus named best of a year in a category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kirkusreviews%2Flist-best-books#inspect) |
| [`kirkusreviews/list-book-lists`](../models/kirkusreviews/list-book-lists.md) | Find themed Kirkus lists (best of a genre, seasonal picks) before get_book_list. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kirkusreviews%2Flist-book-lists#inspect) |
| [`kirkusreviews/list-books`](../models/kirkusreviews/list-books.md) | List Kirkus-reviewed book titles, authors, review links, and star ratings filtered by genre, subgenre, bestsellers, and award status. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kirkusreviews%2Flist-books#inspect) |
| [`kirkusreviews/search-books`](../models/kirkusreviews/search-books.md) | Find the Kirkus review URL for a book before get_review, or check whether Kirkus reviewed it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=kirkusreviews%2Fsearch-books#inspect) |

## Quick start

[Preview `kirkusreviews/get-article` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=kirkusreviews%2Fget-article) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kirkusreviews/get-article", "url": "https://www.kirkusreviews.com/news-and-features/articles/winners-of-the-2026-national-book-awards-revealed/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
