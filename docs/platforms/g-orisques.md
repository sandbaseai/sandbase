# Géorisques API: 4 endpoints with pricing and code examples

Call 4 Géorisques endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`georisques-gouv-fr/get-commune-risks`](../models/georisques-gouv-fr/get-commune-risks.md) | Checking all identified natural and technological risks (flooding, seismic, industrial, hazmat) for a French municipality. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=georisques-gouv-fr%2Fget-commune-risks#inspect) |
| [`georisques-gouv-fr/get-seismic-and-radon`](../models/georisques-gouv-fr/get-seismic-and-radon.md) | Checking seismic hazard level (1-5) and radon potential category (1-3) for a French municipality. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=georisques-gouv-fr%2Fget-seismic-and-radon#inspect) |
| [`georisques-gouv-fr/list-catnat`](../models/georisques-gouv-fr/list-catnat.md) | Auditing historical flood, drought, storm, or landslide disaster declarations for a French commune. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=georisques-gouv-fr%2Flist-catnat#inspect) |
| [`georisques-gouv-fr/search-installations`](../models/georisques-gouv-fr/search-installations.md) | Finding Seveso or ICPE-regulated industrial facilities, SIRET numbers, and inspection regimes in a French commune. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=georisques-gouv-fr%2Fsearch-installations#inspect) |

## Quick start

[Preview `georisques-gouv-fr/get-commune-risks` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=georisques-gouv-fr%2Fget-commune-risks) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "georisques-gouv-fr/get-commune-risks", "code_insee": "75056"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
