# US Census Bureau Geocoder API: 3 endpoints with pricing and code examples

Call 3 US Census Bureau Geocoder endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`geocoding-geo-census/batch-geocode`](../models/geocoding-geo-census/batch-geocode.md) | Use to standardize, geocode or tract-code a list of addresses and flag the ones that do not match. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geocoding-geo-census%2Fbatch-geocode#inspect) |
| [`geocoding-geo-census/geocode`](../models/geocoding-geo-census/geocode.md) | Use to check that a US address exists in the Census address ranges, to get coordinates for it, or to find the census tract, county or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geocoding-geo-census%2Fgeocode#inspect) |
| [`geocoding-geo-census/geographies-at`](../models/geocoding-geo-census/geographies-at.md) | Use when you already have coordinates (from a GPS fix, openstreetmap-org or another geocoder) and need the census tract, county FIPS code… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=geocoding-geo-census%2Fgeographies-at#inspect) |

## Quick start

[Preview `geocoding-geo-census/batch-geocode` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=geocoding-geo-census%2Fbatch-geocode) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "geocoding-geo-census/batch-geocode", "addresses": [{"id": "1", "zip": "20500", "city": "Washington", "state": "DC", "street": "1600 Pennsylvania Ave NW"}]}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
