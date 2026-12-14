# OpenStreetMap Reverse Geocode API: pricing, parameters and code examples

`openstreetmap/reverse-geocode` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You have a lat/lon and need the OSM object and address there.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/reverse-geocode"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/reverse-geocode', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openstreetmap/reverse-geocode", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openstreetmap/reverse-geocode", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/openstreetmap/reverse-geocode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lat` | number |  | Lat.  |
| `lon` | number |  | Lon.  |
| `url` | string |  | A pasted Nominatim reverse URL (`https://nominatim.openstreetmap.org/reverse?lat=..&lon=..&zoom=..`). Fills `lat`, `lon`, `zoom` and `language` when not given explicitly.  |
| `zoom` | number |  | Level of detail, 0 (country) to 18 (building).  |
| `language` | string |  | BCP-47 language for names (`accept-language`), e.g. `pt-BR`; the source default (English) when omitted.  |

## Details

This API performs reverse geocoding to resolve a geographic coordinate into an OpenStreetMap place and address. It accepts latitude and longitude coordinates, an optional zoom level from 0 to 18 to control granularity, or a raw Nominatim reverse URL. Responses include structured address components, bounding box coordinates, and OpenStreetMap identifiers.

### Use cases

- Identify the city, region, and country associated with a device's GPS fix.
- Resolve delivery pickup coordinates to a street address or building.
- Retrieve OpenStreetMap relation or way IDs from coordinates to query detailed element tags.
- Display localized place names and administrative boundaries on a mapping dashboard.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/reverse-geocode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"lat": -30.0325, "lon": -51.2304, "zoom": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `language` | string | No | BCP-47 language for names (`accept-language`), e.g. `pt-BR`; the source default (English) when omitted. |
| `lat` | number | No | Lat. |
| `lon` | number | No | Lon. |
| `url` | string | No | A pasted Nominatim reverse URL (`https://nominatim.openstreetmap.org/reverse?lat=..&lon=..&zoom=..`). Fills `lat`, `lon`, `zoom` and `language` when not given explicitly. |
| `zoom` | number | No | Level of detail, 0 (country) to 18 (building). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Data © OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright",
  "lat": -30.0325,
  "lon": -51.2304,
  "observed_at_ms": 1797262638478,
  "place": {
    "address": {
      "ISO3166-2-lvl4": "BR-RS",
      "country": "Brazil",
      "country_code": "br",
      "municipality": "Porto Alegre",
      "region": "South Region",
      "state": "Rio Grande do Sul"
    },
    "addresstype": "municipality",
    "boundingbox": {
      "east": -51.0188522,
      "north": -29.9324744,
      "south": -30.2694499,
      "west": -51.3034404
    },
    "category": "boundary",
    "display_name": "Porto Alegre, Rio Grande do Sul, South Region, Brazil",
    "extratags": {
      "IBGE:GEOCODIGO": "4314902",
      "admin_level": "8",
      "flag": "http://upload.wikimedia.org/wikipedia/commons/3/39/Bandeira_de_Porto_Alegre_%28RS%29.svg",
      "population": "1332833",
      "population:date": "2023-08-31",
      "state_capital": "yes",
      "website": "http://www.portoalegre.rs.gov.br/",
      "wikidata": "Q40269",
      "wikipedia": "pt:Porto Alegre"
    },
    "geojson": null,
    "importance": 0.6801365745834766,
    "lat": -30.1009166,
    "lon": -51.1887882,
    "name": "Porto Alegre",
    "osm_id": 242397,
    "osm_type": "relation",
    "place_id": 8356226,
    "place_rank": 16,
    "type": "administrative",
    "url": "https://www.openstreetmap.org/relation/242397"
  },
  "source_url": "https://nominatim.openstreetmap.org/reverse?format=jsonv2&lat=-30.0325&lon=-51.2304&zoom=10&addressdetails=1&extratags=1",
  "zoom": 10
}
```

### Response fields

| Field | Meaning |
|---|---|
| `attribution` | The OpenStreetMap copyright and Open Database License (ODbL) notice applicable to the returned data. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the reverse geocode was processed. |
| `place.display_name` | The full, comma-separated formatted address label for the resolved location. |
| `place.address.country_code` | Two-letter ISO 3166-1 country code in lowercase. |
| `place.boundingbox` | An object containing the north, south, east, and west geographic coordinate limits of the place. |
| `place.osm_id` | The integer OpenStreetMap identifier for the matching spatial feature. |
| `place.osm_type` | The OpenStreetMap element type, such as 'node', 'way', or 'relation'. |
| `place.extratags` | A key-value map of supplementary metadata from OpenStreetMap, such as administrative levels, Wikidata IDs, or population statistics. |
| `source_url` | The upstream Nominatim query URL used to retrieve the location details. |

### Notes

- The `zoom` parameter accepts values from 0 (country level) to 18 (building level), controlling the scale of the matched place.
- You can supply a full Nominatim URL in the `url` parameter instead of specifying `lat`, `lon`, and `zoom` individually.
- To look up coordinates from a text address instead, use the [openstreetmap/geocode](/apis/openstreetmap/geocode) endpoint, or fetch raw feature details using [openstreetmap/get-element](/apis/openstreetmap/get-element).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/reverse-geocode.json`](../../../catalog/models/openstreetmap/reverse-geocode.json) · Store page: https://www.sandbase.ai/model/openstreetmap/reverse-geocode
