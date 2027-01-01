# National Diet Library of Japan API: 1 endpoints with pricing and code examples

Call 1 National Diet Library of Japan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ndl-go-jp/lookup-isbn`](../models/ndl-go-jp/lookup-isbn.md) | Retrieving authoritative Japanese bibliographic metadata (title, katakana reading, authors, publisher, NDL Bib ID, JPNO, subjects, and… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=ndl-go-jp%2Flookup-isbn#inspect) |

## Quick start

[Preview `ndl-go-jp/lookup-isbn` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ndl-go-jp%2Flookup-isbn) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ndl-go-jp/lookup-isbn", "isbn": "410209704X"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
