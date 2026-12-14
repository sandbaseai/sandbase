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

Reverse-geocode a coordinate with Nominatim (`GET nominatim.openstreetmap.org/reverse`, jsonv2): the nearest place at the requested `zoom` (18 building, 16 street, 14 suburb, 10 city, 3 country) with its OSM type/id, address and bounding box. Give `lat` and `lon`, or a pasted Nominatim reverse URL in `url`. One Nominatim request per call; the output carries the ODbL `attribution`.

### When to use

You have a lat/lon and need the OSM object and address there.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/reverse-geocode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Data © OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright",
  "lat": -30.0325,
  "lon": -51.2304,
  "observed_at_ms": 1790759164651,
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

### Notes

- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/reverse-geocode.json`](../../../catalog/models/openstreetmap/reverse-geocode.json) · Store page: https://www.sandbase.ai/model/openstreetmap/reverse-geocode
