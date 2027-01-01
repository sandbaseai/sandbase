# Photon OpenStreetMap Geocoder API: 2 endpoints with pricing and code examples

Call 2 Photon OpenStreetMap Geocoder endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`photon-komoot/geocode`](../models/photon-komoot/geocode.md) | Convert a free-text place or address query into latitude/longitude coordinates and structured OSM metadata. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=photon-komoot%2Fgeocode#inspect) |
| [`photon-komoot/reverse-geocode`](../models/photon-komoot/reverse-geocode.md) | Resolve a latitude/longitude coordinate pair into nearby street, landmark, city, and country metadata. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=photon-komoot%2Freverse-geocode#inspect) |

## Quick start

[Preview `photon-komoot/geocode` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=photon-komoot%2Fgeocode) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "photon-komoot/geocode", "query": "San Francisco"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
