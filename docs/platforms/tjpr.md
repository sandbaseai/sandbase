# TJPR API: 2 endpoints with pricing and code examples

Call 2 TJPR endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tjpr-jus-br/get-process-decisions`](../models/tjpr-jus-br/get-process-decisions.md) | Looking up published TJPR acordaos and decisions for a known Parana court case number. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=tjpr-jus-br%2Fget-process-decisions#inspect) |
| [`tjpr-jus-br/search-jurisprudencia`](../models/tjpr-jus-br/search-jurisprudencia.md) | Searching Parana state court (TJPR) case law, ementas, rapporteurs, chambers, and judgment dates by keyword. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=tjpr-jus-br%2Fsearch-jurisprudencia#inspect) |

## Quick start

[Preview `tjpr-jus-br/get-process-decisions` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tjpr-jus-br%2Fget-process-decisions) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tjpr-jus-br/get-process-decisions", "process_number": "0000154-12.2025.8.16.0037"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
