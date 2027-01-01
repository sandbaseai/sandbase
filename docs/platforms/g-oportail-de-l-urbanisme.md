# Géoportail de l'Urbanisme API: 3 endpoints with pricing and code examples

Call 3 Géoportail de l'Urbanisme endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`geoportail-urbanisme-gouv-fr/get-document`](../models/geoportail-urbanisme-gouv-fr/get-document.md) | Inspecting a specific PLU, PSMV, or SUP document's legal status and official PDF file download links. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=geoportail-urbanisme-gouv-fr%2Fget-document#inspect) |
| [`geoportail-urbanisme-gouv-fr/lookup-grid`](../models/geoportail-urbanisme-gouv-fr/lookup-grid.md) | Resolving a French INSEE code to its official GPU partition title and type before querying planning documents. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=geoportail-urbanisme-gouv-fr%2Flookup-grid#inspect) |
| [`geoportail-urbanisme-gouv-fr/search-documents`](../models/geoportail-urbanisme-gouv-fr/search-documents.md) | Finding active zoning plans and public-utility servitudes for a French municipality or department. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=geoportail-urbanisme-gouv-fr%2Fsearch-documents#inspect) |

## Quick start

[Preview `geoportail-urbanisme-gouv-fr/get-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=geoportail-urbanisme-gouv-fr%2Fget-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "geoportail-urbanisme-gouv-fr/get-document", "id": "9ec81275462c4226fdeba75d8b0b8b40"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
