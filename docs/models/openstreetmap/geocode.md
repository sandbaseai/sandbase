# OpenStreetMap Geocode API: pricing, parameters and code examples

`openstreetmap/geocode` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to turn a place name (city, neighbourhood, street, POI) into OSM ids, coordinates, a bbox or a boundary polygon.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API resolves free-text queries, structured address fields, or existing Nominatim search URLs into OpenStreetMap places. It returns coordinates, bounding boxes, granular address components, OpenStreetMap entity identifiers, and optional GeoJSON geometries. Responses also include extra metadata tags such as population counts and Wikidata IDs.

### Use cases

- Locate a city or neighborhood and retrieve its bounding box to query map features.
- Resolve a street address into geographic coordinates for mapping or routing workflows.
- Retrieve the OpenStreetMap relation ID and GeoJSON boundary of an administrative region.
- Convert user-entered location text into standardized ISO country and state codes.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/geocode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Porto Alegre"}'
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
  "attribution": "Data © OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright",
  "continuation": null,
  "count": 4,
  "observed_at_ms": 1797262624179,
  "query": "Porto Alegre",
  "results": [
    {
      "address": {
        "ISO3166-2-lvl4": "BR-RS",
        "city": "Porto Alegre",
        "country": "Brazil",
        "country_code": "br",
        "municipality": "Porto Alegre",
        "region": "South Region",
        "state": "Rio Grande do Sul"
      },
      "addresstype": "city",
      "boundingbox": {
        "east": -51.0188522,
        "north": -29.9324744,
        "south": -30.2694499,
        "west": -51.3034404
      },
      "category": "boundary",
      "display_name": "Porto Alegre, Rio Grande do Sul, South Region, Brazil",
      "extratags": {
        "IBGE:GEOCODIGO": "431490205",
        "admin_level": "9",
        "capital": "4",
        "ele": "10",
        "flag": "http://upload.wikimedia.org/wikipedia/commons/3/39/Bandeira_de_Porto_Alegre_%28RS%29.svg",
        "linked_place": "city",
        "population": "1332845",
        "population:date": "2022",
        "ref:LOCODE": "BRPOA",
        "state_capital": "yes",
        "website": "http://www.portoalegre.rs.gov.br/",
        "wikidata": "Q40269",
        "wikipedia": "pt:Porto Alegre"
      },
      "geojson": null,
      "importance": 0.6801365745834766,
      "lat": -30.0324999,
      "lon": -51.2303767,
      "name": "Porto Alegre",
      "osm_id": 20676578,
      "osm_type": "relation",
      "place_id": 422185778,
      "place_rank": 18,
      "type": "administrative",
      "url": "https://www.openstreetmap.org/relation/20676578"
    }
  ],
  "source_url": "https://nominatim.openstreetmap.org/search?format=jsonv2&addressdetails=1&extratags=1&limit=10&q=Porto+Alegre",
  "structured": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `attribution` | The Open Database License (ODbL) copyright and attribution string for the data. |
| `results[].place_id` | An internal integer identifier assigned by Nominatim for the specific place record. |
| `results[].osm_type` | The OpenStreetMap data primitive type, such as 'node', 'way', or 'relation'. |
| `results[].osm_id` | The unique numeric ID of the entity in OpenStreetMap, which can be retrieved with [openstreetmap/get-element](/apis/openstreetmap/get-element). |
| `results[].lat` | The latitude of the place's centroid in decimal degrees. |
| `results[].lon` | The longitude of the place's centroid in decimal degrees. |
| `results[].boundingbox` | An object containing the northern, southern, eastern, and western coordinate extents in decimal degrees. |
| `results[].address` | A key-value breakdown of address components, such as city, state, country, and ISO subdivision codes. |
| `results[].extratags` | A dictionary of supplementary OpenStreetMap tags, such as admin levels, population, or Wikidata links. |
| `results[].geojson` | The GeoJSON geometry object for the place boundary, populated when polygon is set to true. |

### Notes

- Use either the unstructured query parameter or structured parameters (street, city, county, state, postalcode, country); they are mutually exclusive.
- Result pagination is handled using the continuation parameter, which passes excluded place IDs from previous calls, with page size capped at 40 via limit.
- To look up the address of a known coordinate pair instead of searching by text, use [openstreetmap/reverse-geocode](/apis/openstreetmap/reverse-geocode).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/geocode.json`](../../../catalog/models/openstreetmap/geocode.json) · Store page: https://www.sandbase.ai/model/openstreetmap/geocode
