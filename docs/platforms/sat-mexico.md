# SAT Mexico API: 9 endpoints with pricing and code examples

Call 9 SAT Mexico endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sat-gob-mx/list-regimenes`](../models/sat-gob-mx/list-regimenes.md) | Enumerate regimes (23 at recording) or resolve a regime slug to its entity code before calling `regimen` or `material`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Flist-regimenes#inspect) |
| [`sat-gob-mx/list-tramites`](../models/sat-gob-mx/list-tramites.md) | Enumerate the catalog of procedure pages (81 at recording) or resolve a slug to an entity without a keyword search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Flist-tramites#inspect) |
| [`sat-gob-mx/material`](../models/sat-gob-mx/material.md) | After `tramite`, `regimen`, `search` or a listing gives you an entity code. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Fmaterial#inspect) |
| [`sat-gob-mx/normatividad`](../models/sat-gob-mx/normatividad.md) | Find Mexican tax and trade regulatory documents, resolutions, and annexes from SAT by required fiscal year, with optional section and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Fnormatividad#inspect) |
| [`sat-gob-mx/offices`](../models/sat-gob-mx/offices.md) | Look up SAT service office addresses, coordinates, and facility details across Mexico. Filter directory results by Mexican state code and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Foffices#inspect) |
| [`sat-gob-mx/regimen`](../models/sat-gob-mx/regimen.md) | Read the official obligations and requirements for a regime such as RESICO, actividades empresariales y profesionales or general de ley… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Fregimen#inspect) |
| [`sat-gob-mx/search`](../models/sat-gob-mx/search.md) | Start here when you have a topic (IVA, CFDI, pagos, retenciones, RFC, fronteriza) and need the slug or entity of the page that covers it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Fsearch#inspect) |
| [`sat-gob-mx/tax-calendar`](../models/sat-gob-mx/tax-calendar.md) | Find filing deadlines (declaracion anual, pagos provisionales, DIOT, informativas) with their legal basis and periodicity. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Ftax-calendar#inspect) |
| [`sat-gob-mx/tramite`](../models/sat-gob-mx/tramite.md) | Read the official requirements and legal basis for a procedure such as factura electronica, complemento de recepcion de pagos or CFDI… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sat-gob-mx%2Ftramite#inspect) |

## Quick start

[Preview `sat-gob-mx/list-regimenes` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sat-gob-mx%2Flist-regimenes) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sat-gob-mx/list-regimenes"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
