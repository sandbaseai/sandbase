# US Department of Justice API API: 2 endpoints with pricing and code examples

Call 2 US Department of Justice API endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`justice/list-blog-entries`](../models/justice/list-blog-entries.md) | Retrieving official DOJ blog posts (Justice Blog, FOIA Post, etc.) or filtering them by title. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=justice%2Flist-blog-entries#inspect) |
| [`justice/list-press-releases`](../models/justice/list-press-releases.md) | Retrieving DOJ press releases, enforcement announcements, indictments, settlements, or filtering them by title. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=justice%2Flist-press-releases#inspect) |

## Quick start

[Preview `justice/list-blog-entries` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=justice%2Flist-blog-entries) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justice/list-blog-entries"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
