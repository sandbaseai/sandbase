# Vaquill API: 4 endpoints with pricing and code examples

Call 4 Vaquill endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vaquill/count`](../models/vaquill/count.md) | Count the law sections in a jurisdiction, corpus, code, title, chapter, or part. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=vaquill%2Fcount#inspect) |
| [`vaquill/coverage`](../models/vaquill/coverage.md) | List which US law corpora are queryable in each jurisdiction, with live section counts. | [$0 per run](https://sandbaseai.github.io/cli/?model=vaquill%2Fcoverage#inspect) |
| [`vaquill/divisions`](../models/vaquill/divisions.md) | Walk a US legal code level by level: titles, chapters, parts, then sections. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=vaquill%2Fdivisions#inspect) |
| [`vaquill/resolve`](../models/vaquill/resolve.md) | Resolve up to 50 Bluebook citation strings to the exact US law sections they name. | [variable (reference: $0.02)](https://sandbaseai.github.io/cli/?model=vaquill%2Fresolve#inspect) |

## Quick start

[Preview `vaquill/count` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vaquill%2Fcount) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vaquill/count"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
