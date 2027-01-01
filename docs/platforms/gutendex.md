# Gutendex API: 2 endpoints with pricing and code examples

Call 2 Gutendex endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gutenberg-gutendex/get-book`](../models/gutenberg-gutendex/get-book.md) | Fetch full metadata and download links for a specific Project Gutenberg book id. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=gutenberg-gutendex%2Fget-book#inspect) |
| [`gutenberg-gutendex/search-books`](../models/gutenberg-gutendex/search-books.md) | Discover Project Gutenberg book ids and download links by title, author, topic, or language. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=gutenberg-gutendex%2Fsearch-books#inspect) |

## Quick start

[Preview `gutenberg-gutendex/get-book` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gutenberg-gutendex%2Fget-book) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gutenberg-gutendex/get-book", "id": 10}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
