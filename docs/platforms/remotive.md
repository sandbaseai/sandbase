# Remotive API: 2 endpoints with pricing and code examples

Call 2 Remotive endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`remotive/categories`](../models/remotive/categories.md) | To find the category names and slugs search_jobs accepts. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=remotive%2Fcategories#inspect) |
| [`remotive/search-jobs`](../models/remotive/search-jobs.md) | To list Remotive's latest public remote jobs, optionally narrowed by keyword, category, company, candidate location or job type. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=remotive%2Fsearch-jobs#inspect) |

## Quick start

[Preview `remotive/categories` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=remotive%2Fcategories) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "remotive/categories"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
