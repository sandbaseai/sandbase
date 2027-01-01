# Rippling API: 2 endpoints with pricing and code examples

Call 2 Rippling endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`ats-rippling/board-filters`](../models/ats-rippling/board-filters.md) | Before filtering list_jobs, or to see where and in which departments an employer is hiring at a glance. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ats-rippling%2Fboard-filters#inspect) |
| [`ats-rippling/list-jobs`](../models/ats-rippling/list-jobs.md) | Start here with an employer's board slug (the path segment of https://ats.rippling.com/<board_slug>/jobs) or a pasted board URL; pass… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=ats-rippling%2Flist-jobs#inspect) |

## Quick start

[Preview `ats-rippling/board-filters` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=ats-rippling%2Fboard-filters) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ats-rippling/board-filters", "board_slug": "swimlane"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
