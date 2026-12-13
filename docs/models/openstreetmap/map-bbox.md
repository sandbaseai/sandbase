# OpenStreetMap Map Bbox API: pricing, parameters and code examples

`openstreetmap/map-bbox` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

A complete dump of a block or plaza for a local database; for category queries over a larger area use `search_elements`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/map-bbox"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/map-bbox', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openstreetmap/map-bbox", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openstreetmap/map-bbox", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/openstreetmap/map-bbox` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A pasted OSM API map URL (`https://api.openstreetmap.org/api/0.6/map.json?bbox=..`); its `bbox` is used when `bbox` is not given.  |
| `bbox` | string |  | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$.  |
| `include_untagged` | boolean |  | Keep untagged nodes (mostly way vertices) in `elements`.  |

## Details

This API downloads all OpenStreetMap elements within a specified bounding box, including nodes, ways, and relations. It requires either a bounding box coordinate string (`bbox`) or a full OpenStreetMap map endpoint link (`url`). The response includes map elements alongside Open Database License (ODbL) attribution.

### Use cases

- Populate a local spatial database with full map data for a single city block or town square.
- Extract complete geometry and relation structures for buildings and pathways in a small neighborhood.
- Download raw feature data within a small defined perimeter to render custom local offline map tiles.
- Inspect all active map features and relations across a specific intersection for urban planning analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/map-bbox" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bbox` | string | No | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$. |
| `include_untagged` | boolean | No | Keep untagged nodes (mostly way vertices) in `elements`. |
| `url` | string | No | A pasted OSM API map URL (`https://api.openstreetmap.org/api/0.6/map.json?bbox=..`); its `bbox` is used when `bbox` is not given. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "1af8d89d9ee198ad837b87127eccd273c86bd137f18007a381a5fee09e0af710",
      "capability": "places/map_bbox",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide `bbox`, or a `url` like https://api.openstreetmap.org/api/0.6/map.json?bbox=..",
        "status": 400
      },
      "feedbackRef": "anvMbZyLkRY",
      "feedbackToken": "v1.WyIxYWY4ZDg5ZDllZTE5OGFkODM3Yjg3MTI3ZWNjZDI3M2M4NmJkMTM3ZjE4MDA3YTM4MWE1ZmVlMDllMGFmNzEwIiwib3BlbnN0cmVldG1hcC1vcmciLCJwbGFjZXMvbWFwX2Jib3giLDE3OTcxNjc4NT...",
      "provider": "openstreetmap-org",
      "providerRequestId": "d67951df-b3f9-44df-b1d4-a0259f85c9ce",
      "workflowRunId": "d67951df-b3f9-44df-b1d4-a0259f85c9ce"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | A list containing operation result objects and service execution metadata. |
| `alexandria[].alexandriaId` | A unique 64-character hexadecimal identifier assigned to this operation. |
| `alexandria[].capability` | The name of the executed service operation, such as 'places/map_bbox'. |
| `alexandria[].error.code` | A machine-readable error code indicating why the request could not be processed. |
| `alexandria[].error.message` | A human-readable string explaining the validation or execution error. |
| `alexandria[].error.status` | The HTTP status code associated with the error response, such as 400. |
| `alexandria[].provider` | The underlying service source name, such as 'openstreetmap-org'. |
| `alexandria[].workflowRunId` | A UUID string identifying the workflow execution run for the request. |

### Notes

- Coordinates in the `bbox` parameter must follow the standard WGS84 decimal format `min_lon,min_lat,max_lon,max_lat`.
- Requests are limited to a maximum bounding area of 0.25 square degrees and up to 50,000 nodes; exceeding these thresholds returns an invalid input error.
- Setting `include_untagged` to `false` reduces response size by stripping out nodes that do not contain tags, such as interior way vertices.
- To retrieve individual elements or version histories outside a bounding box, use [openstreetmap/get-element](/apis/openstreetmap/get-element) or [openstreetmap/element-history](/apis/openstreetmap/element-history).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/map-bbox.json`](../../../catalog/models/openstreetmap/map-bbox.json) · Store page: https://www.sandbase.ai/model/openstreetmap/map-bbox
