# IMSLP Petrucci Music Library API: 4 endpoints with pricing and code examples

Call 4 IMSLP Petrucci Music Library endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`imslp/get-page`](../models/imslp/get-page.md) | Inspecting an IMSLP work page's categories, score file listings, instrumentation, and revision metadata. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=imslp%2Fget-page#inspect) |
| [`imslp/list-category-members`](../models/imslp/list-category-members.md) | List compositions, pages, and subcategories for any IMSLP category. Provide a category name with optional pagination limits to get titles… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=imslp%2Flist-category-members#inspect) |
| [`imslp/list-recent-changes`](../models/imslp/list-recent-changes.md) | Monitoring newly added scores, recordings, and work page updates on IMSLP. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=imslp%2Flist-recent-changes#inspect) |
| [`imslp/search-pages`](../models/imslp/search-pages.md) | Finding IMSLP work titles, composers, opus numbers, or category pages matching a search query. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=imslp%2Fsearch-pages#inspect) |

## Quick start

[Preview `imslp/get-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=imslp%2Fget-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "imslp/get-page", "title": "Symphony No.5, Op.67 (Beethoven, Ludwig van)"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
