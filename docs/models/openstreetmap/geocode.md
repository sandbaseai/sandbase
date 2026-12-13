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

The OpenStreetMap Geocode API searches for locations and returns OpenStreetMap IDs, coordinates, bounding boxes, address details, and optional GeoJSON boundary polygons. It requires either a free-text `query` string or at least one structured address component such as `street`, `city`, `postalcode`, or `country`. You can also provide an existing Nominatim search URL directly via the `url` parameter.

### Use cases

- Locate latitude and longitude coordinates and bounding boxes from user-submitted text addresses.
- Retrieve OpenStreetMap element IDs and categories to inspect features with [openstreetmap/get-element](/apis/openstreetmap/get-element).
- Extract administrative GeoJSON boundary polygons for cities or neighborhoods using the polygon toggle.
- Restrict structured address searches to specific countries using ISO 3166-1 alpha-2 country codes.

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

### Response fields

| Field | Meaning |
|---|---|
| `creditsCost` | The total credit cost deducted for executing this API call. |
| `alexandria[].alexandriaId` | The unique internal identifier for this operation execution. |
| `alexandria[].capability` | The execution capability invoked, set to places/geocode. |
| `alexandria[].provider` | The external data provider name, set to openstreetmap-org. |
| `alexandria[].providerRequestId` | The request identifier returned by or tracked for the provider call. |
| `alexandria[].workflowRunId` | The unique execution identifier for the automated workflow run. |
| `alexandria[].error.code` | The machine-readable error code if the request parameters fail validation. |
| `alexandria[].error.message` | A human-readable explanation of why the geocoding request was rejected. |
| `alexandria[].error.status` | The numeric HTTP status code associated with the execution error. |

### Notes

- Requests must include a non-empty `query` or at least one structured field (`street`, `city`, `county`, `state`, `country`, `postalcode`); passing an empty request object results in an invalid_option error with status 400.
- Results per page can be adjusted using the `limit` parameter up to a maximum cap of 40.
- Pagination is handled by passing the opaque `continuation` token returned from earlier result sets.
- To convert coordinates back into place names and addresses, use [openstreetmap/reverse-geocode](/apis/openstreetmap/reverse-geocode).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/geocode.json`](../../../catalog/models/openstreetmap/geocode.json) · Store page: https://www.sandbase.ai/model/openstreetmap/geocode
