# Gob.pe API: 2 endpoints with pricing and code examples

Call 2 Gob.pe endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gob-pe/get-document`](../models/gob-pe/get-document.md) | Fetching the full details and official PDF attachments of a specific gob.pe legal norm or announcement URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gob-pe%2Fget-document#inspect) |
| [`gob-pe/search`](../models/gob-pe/search.md) | Searching Peruvian government legal norms (normas), institutional news (noticias), agencies (instituciones), or public services on gob.pe. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=gob-pe%2Fsearch#inspect) |

## Quick start

[Preview `gob-pe/get-document` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gob-pe%2Fget-document) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gob-pe/get-document", "url": "https://www.gob.pe/institucion/indecopi/normas-legales/3462650-decreto_ley-25868"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
