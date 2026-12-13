# OpenStreetMap Geocode API: pricing, parameters and code examples

`openstreetmap/geocode` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to turn a place name (city, neighbourhood, street, POI) into OSM ids, coordinates, a bbox or a boundary polygon.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/geocode"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/geocode', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openstreetmap/geocode", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openstreetmap/geocode", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/openstreetmap/geocode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted Nominatim search URL (`https://nominatim.openstreetmap.org/search?q=..` or structured `street`/`city`/... parameters, `countrycodes`, `limit`, `polygon_geojson`, `accept-language`). Fills every field not given…  |
| `city` | string |  | City.  |
| `limit` | number |  | Results per page (Nominatim caps at 40).  |
| `query` | string |  | Free-text query, e.g. `Moinhos de Vento, Porto Alegre`. Mutually exclusive with the structured fields.  |
| `state` | string |  | State.  |
| `county` | string |  | County.  |
| `street` | string |  | `<housenumber> <streetname>` (structured query).  |
| `country` | string |  | Country.  |
| `polygon` | boolean |  | Include the place geometry as GeoJSON (`polygon_geojson=1`).  |
| `language` | string |  | BCP-47 language for names (`accept-language`), e.g. `pt-BR`; the source default (English) when omitted.  |
| `postalcode` | string |  | Postalcode.  |
| `continuation` | string |  | Opaque continuation from a previous page (the excluded place ids).  |
| `country_codes` | array |  | Restrict results to these ISO 3166-1 alpha-2 countries.  |

## Details

Geocode a free-text query (`query`) or a structured address (`street`, `city`, `county`, `state`, `country`, `postalcode`) with Nominatim (`GET nominatim.openstreetmap.org/search`, format jsonv2, addressdetails and extratags on). Returns places with their OSM type and id, coordinates, category/type, address breakdown and bounding box; with `polygon: true` also the boundary GeoJSON, so a city or neighbourhood polygon can feed `search_elements`. Continues with `continuation` (Nominatim `exclude_place_ids`). Accepts a pasted Nominatim search URL in `url`. One Nominatim request per call (usage policy: at most 1 request/s, identifying User-Agent, no autocomplete or bulk geocoding); every output carries the ODbL `attribution`.

### When to use

Start here to turn a place name (city, neighbourhood, street, POI) into OSM ids, coordinates, a bbox or a boundary polygon.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/geocode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `city` | string | No | City. |
| `continuation` | string | No | Opaque continuation from a previous page (the excluded place ids). |
| `country` | string | No | Country. |
| `country_codes` | array<string> | No | Restrict results to these ISO 3166-1 alpha-2 countries. |
| `county` | string | No | County. |
| `language` | string | No | BCP-47 language for names (`accept-language`), e.g. `pt-BR`; the source default (English) when omitted. |
| `limit` | number | No | Results per page (Nominatim caps at 40). |
| `polygon` | boolean | No | Include the place geometry as GeoJSON (`polygon_geojson=1`). |
| `postalcode` | string | No | Postalcode. |
| `query` | string | No | Free-text query, e.g. `Moinhos de Vento, Porto Alegre`. Mutually exclusive with the structured fields. |
| `state` | string | No | State. |
| `street` | string | No | `<housenumber> <streetname>` (structured query). |
| `url` | string | No | A pasted Nominatim search URL (`https://nominatim.openstreetmap.org/search?q=..` or structured `street`/`city`/... parameters, `countrycodes`, `limit`, `polygon_geojson`, `accept-language`). Fills every field not given explicitly; explicit inputs win. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "7ddb5ab65d5837c704a91832f7f3b97c49fc951c45014739d4dd55f618715936",
      "capability": "places/geocode",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide a non-blank `query` or at least one structured field (street, city, county, state, country, postalcode)",
        "status": 400
      },
      "feedbackRef": "angXuVjwxyy",
      "feedbackToken": "v1.WyI3ZGRiNWFiNjVkNTgzN2M3MDRhOTE4MzJmN2YzYjk3YzQ5ZmM5NTFjNDUwMTQ3MzlkNGRkNTVmNjE4NzE1OTM2Iiwib3BlbnN0cmVldG1hcC1vcmciLCJwbGFjZXMvZ2VvY29kZSIsMTc5NzE2Nzg1MV...",
      "provider": "openstreetmap-org",
      "providerRequestId": "d32ff534-980a-4f4a-82ec-f9c207bb3863",
      "workflowRunId": "d32ff534-980a-4f4a-82ec-f9c207bb3863"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from OpenStreetMap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/geocode.json`](../../../catalog/models/openstreetmap/geocode.json) · Store page: https://www.sandbase.ai/model/openstreetmap/geocode
