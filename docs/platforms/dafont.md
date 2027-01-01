# DaFont API: 4 endpoints with pricing and code examples

Call 4 DaFont endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`dafont/browse-fonts`](../models/dafont/browse-fonts.md) | Listing the most popular fonts, recently added fonts, or fonts in a specific DaFont theme category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dafont%2Fbrowse-fonts#inspect) |
| [`dafont/get-font`](../models/dafont/get-font.md) | Pull font metadata, licensing terms, download URLs, archive contents, and download statistics from DaFont by passing a font slug or full… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dafont%2Fget-font#inspect) |
| [`dafont/list-categories`](../models/dafont/list-categories.md) | Discovering valid category_id values for browse_fonts. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dafont%2Flist-categories#inspect) |
| [`dafont/search-fonts`](../models/dafont/search-fonts.md) | Finding downloadable fonts, authors, licenses, download counts, and categories matching a query. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=dafont%2Fsearch-fonts#inspect) |

## Quick start

[Preview `dafont/browse-fonts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=dafont%2Fbrowse-fonts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "dafont/browse-fonts"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
