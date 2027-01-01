# Sanity Documentation API: 3 endpoints with pricing and code examples

Call 3 Sanity Documentation endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sanity/get-doc`](../models/sanity/get-doc.md) | Get full Markdown content, document titles, and structured headings for any Sanity documentation page by passing a page path or URL slug. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sanity%2Fget-doc#inspect) |
| [`sanity/list-doc-sections`](../models/sanity/list-doc-sections.md) | Discovering available Sanity documentation sections (such as content-lake, http-reference, cli-reference, blueprints, apis-and-sdks)… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sanity%2Flist-doc-sections#inspect) |
| [`sanity/search-section-docs`](../models/sanity/search-section-docs.md) | Finding specific Sanity documentation pages for GROQ queries, Content Lake datasets, HTTP API endpoints, CLI commands, or SDKs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=sanity%2Fsearch-section-docs#inspect) |

## Quick start

[Preview `sanity/get-doc` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sanity%2Fget-doc) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sanity/get-doc", "slug": "content-lake/how-queries-work"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
