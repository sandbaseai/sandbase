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

### Notes

- Data comes from OpenStreetMap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/reverse-geocode.json`](../../../catalog/models/openstreetmap/reverse-geocode.json) · Store page: https://www.sandbase.ai/model/openstreetmap/reverse-geocode
