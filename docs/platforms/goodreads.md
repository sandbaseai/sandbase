# Goodreads API: 9 endpoints with pricing and code examples

Call 9 Goodreads endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`goodreads/author`](../models/goodreads/author.md) | Pass an author id or URL (book.authors[].author_id). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Fauthor#inspect) |
| [`goodreads/author-books`](../models/goodreads/author-books.md) | An author's bibliography with ratings, most popular first. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Fauthor-books#inspect) |
| [`goodreads/book`](../models/goodreads/book.md) | Ratings, genres, series and identifiers for one book. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Fbook#inspect) |
| [`goodreads/book-reviews`](../models/goodreads/book-reviews.md) | What readers say about a book beyond the average rating. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Fbook-reviews#inspect) |
| [`goodreads/choice-awards`](../models/goodreads/choice-awards.md) | Readers' book-of-the-year picks by genre. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Fchoice-awards#inspect) |
| [`goodreads/list-books`](../models/goodreads/list-books.md) | Community-voted book lists such as 'Best Books Ever' (list 1). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Flist-books#inspect) |
| [`goodreads/quotes`](../models/goodreads/quotes.md) | Pass exactly one of `book` (id, URL or ISBN) or `author` (id or URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Fquotes#inspect) |
| [`goodreads/search-books`](../models/goodreads/search-books.md) | Find the Goodreads book id for a title or author before calling book, book_reviews or quotes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Fsearch-books#inspect) |
| [`goodreads/series`](../models/goodreads/series.md) | Reading order and ratings across a series. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=goodreads%2Fseries#inspect) |

## Quick start

[Preview `goodreads/author` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=goodreads%2Fauthor) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "goodreads/author", "author": "656983"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
