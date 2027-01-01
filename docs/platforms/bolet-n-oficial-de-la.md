# Boletín Oficial de la API: 2 endpoints with pricing and code examples

Call 2 Boletín Oficial de la endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`boletinoficial-gob-ar/get-notice`](../models/boletinoficial-gob-ar/get-notice.md) | Reading the full official text, issuing organism, resolution title, and code of a specific Boletín Oficial notice URL. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=boletinoficial-gob-ar%2Fget-notice#inspect) |
| [`boletinoficial-gob-ar/list-section`](../models/boletinoficial-gob-ar/list-section.md) | Browsing or filtering today's published decrees, laws, resolutions, or procurement notices in the Boletín Oficial de la República Argentina. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=boletinoficial-gob-ar%2Flist-section#inspect) |

## Quick start

[Preview `boletinoficial-gob-ar/get-notice` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=boletinoficial-gob-ar%2Fget-notice) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "boletinoficial-gob-ar/get-notice", "url": "https://www.boletinoficial.gob.ar/detalleAviso/primera/352009/20261218"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
