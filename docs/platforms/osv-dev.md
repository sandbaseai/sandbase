# OSV.dev API: 3 endpoints with pricing and code examples

Call 3 OSV.dev endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`osv/query`](../models/osv/query.md) | "Is lodash 4.17.15 vulnerable?", "what should I upgrade to": one package at a time. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=osv%2Fquery#inspect) |
| [`osv/query-batch`](../models/osv/query-batch.md) | Auditing a dependency list or lockfile: which of these packages at these versions have known vulnerabilities. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=osv%2Fquery-batch#inspect) |
| [`osv/vuln`](../models/osv/vuln.md) | Details of one vulnerability id from query or query_batch, or a CVE/GHSA someone mentions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=osv%2Fvuln#inspect) |

## Quick start

[Preview `osv/query` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=osv%2Fquery) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "osv/query", "ecosystem": "npm", "name": "lodash", "version": "4.17.15"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
