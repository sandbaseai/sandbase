# gob.mx API: 6 endpoints with pricing and code examples

Call 6 gob.mx endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`gob-mx/get-content`](../models/gob-mx/get-content.md) | Pass the `agency` and `slug` of a card from list_archive with section articulos (kind articulo), documentos (documento), videos (video) or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gob-mx%2Fget-content#inspect) |
| [`gob-mx/get-gallery`](../models/gob-mx/get-gallery.md) | Pass the `agency` and `slug` of a card from list_archive with section galerias, for example official photographs of a road construction… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gob-mx%2Fget-gallery#inspect) |
| [`gob-mx/get-press-release`](../models/gob-mx/get-press-release.md) | Pass the `agency` and `slug` of a card from list_archive with section prensa. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gob-mx%2Fget-press-release#inspect) |
| [`gob-mx/get-tramite`](../models/gob-mx/get-tramite.md) | When you have a trámite homoclave such as IMSS-02-001 or CONAGUA-01-001 (printed on official forms and in gob.mx trámite links). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gob-mx%2Fget-tramite#inspect) |
| [`gob-mx/list-agencies`](../models/gob-mx/list-agencies.md) | Start here when you do not know an agency's slug (`sre`, `presidencia`, `salud`, ...). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gob-mx%2Flist-agencies#inspect) |
| [`gob-mx/list-archive`](../models/gob-mx/list-archive.md) | Discover content of one agency: galleries of road projects (agency sict, section galerias), press releases mentioning a keyword in a date… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=gob-mx%2Flist-archive#inspect) |

## Quick start

[Preview `gob-mx/get-content` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=gob-mx%2Fget-content) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "gob-mx/get-content", "agency": "sict", "kind": "documento", "slug": "anuario-estadistico-del-sector-de-infraestructura-comunicaciones-y-transportes-2025"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
