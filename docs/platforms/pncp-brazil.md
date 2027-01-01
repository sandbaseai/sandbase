# PNCP Brazil API: 1 endpoints with pricing and code examples

Call 1 PNCP Brazil endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`pncp-gov-br/procurement-search`](../models/pncp-gov-br/procurement-search.md) | Search Brazilian tender, contract, and minute summaries from the PNCP portal using keyword queries, document type, state code, modality,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=pncp-gov-br%2Fprocurement-search#inspect) |

## Quick start

[Preview `pncp-gov-br/procurement-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=pncp-gov-br%2Fprocurement-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "pncp-gov-br/procurement-search", "query": "notebook"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
