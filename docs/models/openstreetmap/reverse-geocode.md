# OpenStreetMap Reverse Geocode API: pricing, parameters and code examples

`openstreetmap/reverse-geocode` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have a lat/lon and need the OSM object and address there.

## Pricing

- **$0.01 per call** (USD)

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

This API reverse-geocodes coordinate pairs to find the nearest OpenStreetMap place, address components, and bounding box. It requires either numeric `lat` and `lon` coordinates or a preformed Nominatim reverse `url`. You can optionally adjust the level of detail with `zoom` and request specific localization using the `language` parameter.

### Use cases

- Resolving mobile device GPS coordinates to a physical street address.
- Finding the administrative municipality or country boundary encompassing a specific point.
- Retrieving the OpenStreetMap object type and ID for a building located at known coordinates.
- Displaying localized address names in a designated language using BCP-47 codes.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "bc4a6baf331418cc6c47abcf66c6000ac9b2abde3875ace13a2531b05cb8fa08",
      "capability": "places/reverse_geocode",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide `lat` and `lon`, or a `url` like https://nominatim.openstreetmap.org/reverse?lat=..&lon=..",
        "status": 400
      },
      "feedbackRef": "aUqutjftzff",
      "feedbackToken": "v1.WyJiYzRhNmJhZjMzMTQxOGNjNmM0N2FiY2Y2NmM2MDAwYWM5YjJhYmRlMzg3NWFjZTEzYTI1MzFiMDVjYjhmYTA4Iiwib3BlbnN0cmVldG1hcC1vcmciLCJwbGFjZXMvcmV2ZXJzZV9nZW9jb2RlIiwxNz...",
      "provider": "openstreetmap-org",
      "providerRequestId": "5d402cc4-6634-4d49-afb2-598f9a052e04",
      "workflowRunId": "5d402cc4-6634-4d49-afb2-598f9a052e04"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the execution results or error details for the geocoding operation. |
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier string. |
| `alexandria[].capability` | The executed operation name, here `places/reverse_geocode`. |
| `alexandria[].error.code` | Error classification code, such as `invalid_option` when required coordinates are missing. |
| `alexandria[].error.message` | Human-readable description of the validation or processing failure. |
| `alexandria[].error.status` | HTTP status code representing the error condition, such as 400. |
| `alexandria[].provider` | Identifier string for the underlying data service, here `openstreetmap-org`. |
| `alexandria[].workflowRunId` | UUID tracking the execution run of the request. |

### Notes

- Requests must include both `lat` and `lon` or a valid `url` containing those parameters; sending an empty request results in an `invalid_option` error.
- The `zoom` parameter takes an integer from 0 (country level) to 18 (building level), controlling the geographic granularity of the matched place.
- For forward geocoding from street addresses to coordinates, use [openstreetmap/geocode](/apis/openstreetmap/geocode).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/reverse-geocode.json`](../../../catalog/models/openstreetmap/reverse-geocode.json) · Store page: https://www.sandbase.ai/model/openstreetmap/reverse-geocode
