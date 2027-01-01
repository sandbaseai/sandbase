# TJSP e-SAJ API: 2 endpoints with pricing and code examples

Call 2 TJSP e-SAJ endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`esaj-tjsp-jus-br/get-case`](../models/esaj-tjsp-jus-br/get-case.md) | After search_cases, or when you already have a CNJ number or a show.do URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=esaj-tjsp-jus-br%2Fget-case#inspect) |
| [`esaj-tjsp-jus-br/get-case-movements`](../models/esaj-tjsp-jus-br/get-case-movements.md) | For the procedural history of a case found with search_cases or get_case. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=esaj-tjsp-jus-br%2Fget-case-movements#inspect) |

## Quick start

[Preview `esaj-tjsp-jus-br/get-case` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=esaj-tjsp-jus-br%2Fget-case) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "esaj-tjsp-jus-br/get-case", "case_number": "1109832-78.2026.8.26.0053"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
