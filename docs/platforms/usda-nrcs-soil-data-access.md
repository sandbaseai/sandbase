# USDA NRCS Soil Data Access API: 3 endpoints with pricing and code examples

Call 3 USDA NRCS Soil Data Access endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sdmdataaccess-nrcs-usda/soils-soil-map-unit`](../models/sdmdataaccess-nrcs-usda/soils-soil-map-unit.md) | Retrieve full soil properties and component soil series for a known SSURGO mukey. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sdmdataaccess-nrcs-usda%2Fsoils-soil-map-unit#inspect) |
| [`sdmdataaccess-nrcs-usda/soils-soil-map-units`](../models/sdmdataaccess-nrcs-usda/soils-soil-map-units.md) | Look up what soils exist at a US latitude/longitude coordinate or list the largest soil map units in a county soil survey area. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sdmdataaccess-nrcs-usda%2Fsoils-soil-map-units#inspect) |
| [`sdmdataaccess-nrcs-usda/survey-areas-soil-survey-area`](../models/sdmdataaccess-nrcs-usda/survey-areas-soil-survey-area.md) | Pull SSURGO metadata, boundary coordinates, publication versions, and acreage for a US soil survey area using its five-character area… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=sdmdataaccess-nrcs-usda%2Fsurvey-areas-soil-survey-area#inspect) |

## Quick start

[Preview `sdmdataaccess-nrcs-usda/soils-soil-map-unit` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sdmdataaccess-nrcs-usda%2Fsoils-soil-map-unit) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sdmdataaccess-nrcs-usda/soils-soil-map-unit", "mukey": "523455"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
