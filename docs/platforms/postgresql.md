# PostgreSQL API: 5 endpoints with pricing and code examples

Call 5 PostgreSQL endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`postgresql/get-doc-page`](../models/postgresql/get-doc-page.md) | To read a specific PostgreSQL documentation or SQL command reference page by URL or version + page filename. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=postgresql%2Fget-doc-page#inspect) |
| [`postgresql/list-news`](../models/postgresql/list-news.md) | To retrieve recent PostgreSQL release announcements, ecosystem updates, and community news. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=postgresql%2Flist-news#inspect) |
| [`postgresql/list-security-advisories`](../models/postgresql/list-security-advisories.md) | To look up PostgreSQL CVEs, affected/fixed versions, CVSS scores, or security vulnerability history. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=postgresql%2Flist-security-advisories#inspect) |
| [`postgresql/list-versions`](../models/postgresql/list-versions.md) | To check current and supported PostgreSQL release versions, latest minor versions, or end-of-life (EOL) dates. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=postgresql%2Flist-versions#inspect) |
| [`postgresql/search-docs`](../models/postgresql/search-docs.md) | To find relevant PostgreSQL SQL reference pages, configuration parameters, or administration docs by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=postgresql%2Fsearch-docs#inspect) |

## Quick start

[Preview `postgresql/get-doc-page` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=postgresql%2Fget-doc-page) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "postgresql/get-doc-page", "page": "sql-vacuum.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
