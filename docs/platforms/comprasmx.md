# ComprasMX API: 3 endpoints with pricing and code examples

Call 3 ComprasMX endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`comprasmx-buengobierno-gob-mx/get-procedure`](../models/comprasmx-buengobierno-gob-mx/get-procedure.md) | Pass a search row's uuid, a pasted sitio publico detail URL, or an exact procedure number such as AA-12-NEF-012NEF001-T-25-2024. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comprasmx-buengobierno-gob-mx%2Fget-procedure#inspect) |
| [`comprasmx-buengobierno-gob-mx/list-agencies`](../models/comprasmx-buengobierno-gob-mx/list-agencies.md) | List Mexican public procurement agencies, administrative codes, and branch classifications from ComprasMX by keyword query and status… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comprasmx-buengobierno-gob-mx%2Flist-agencies#inspect) |
| [`comprasmx-buengobierno-gob-mx/search-procedures`](../models/comprasmx-buengobierno-gob-mx/search-procedures.md) | Search Mexican federal procurement procedures and draft tenders by keyword, agency ID, status, and date to get paginated metadata and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=comprasmx-buengobierno-gob-mx%2Fsearch-procedures#inspect) |

## Quick start

[Preview `comprasmx-buengobierno-gob-mx/get-procedure` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=comprasmx-buengobierno-gob-mx%2Fget-procedure) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "comprasmx-buengobierno-gob-mx/get-procedure", "procedure_number": "AA-12-NEF-012NEF001-T-25-2024"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
