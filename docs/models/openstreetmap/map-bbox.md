# OpenStreetMap Map Bbox API: pricing, parameters and code examples

`openstreetmap/map-bbox` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

A complete dump of a block or plaza for a local database; for category queries over a larger area use `search_elements`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

This API downloads all OpenStreetMap elements within a specified bounding box, including nodes, ways, and relations. It requires either a bounding box string formatted as `min_lon,min_lat,max_lon,max_lat` in WGS84 coordinates or a direct OSM map URL. Use it to extract complete map geometry and metadata for small geographic areas.

### Use cases

- Populate a local database with full street, building, and node data for a single city block.
- Render custom vector geometries and pedestrian pathways for a public plaza or park.
- Inspect all physical features and metadata within a specific property parcel.
- Extract raw node and way structures to calculate detailed walkability or indoor-outdoor transitions for a venue.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/map-bbox" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbox": "-51.2306,-30.0333,-51.2301,-30.0329"}'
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
  "attribution": "Data © OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright",
  "bounds": {
    "max_lat": -30.0329,
    "max_lon": -51.2301,
    "min_lat": -30.0333,
    "min_lon": -51.2306
  },
  "count": 69,
  "elements": [
    {
      "changeset": 30076635,
      "id": 2280321855,
      "lat": -30.0330707,
      "lon": -51.2303404,
      "members": null,
      "nodes": null,
      "tags": {},
      "timestamp": "2015-04-08T23:01:24Z",
      "type": "node",
      "uid": 1852029,
      "url": "https://www.openstreetmap.org/node/2280321855",
      "user": "smaprs",
      "version": 10,
      "visible": true
    }
  ],
  "node_count": 61,
  "observed_at_ms": 1797262628923,
  "relation_count": 0,
  "source_url": "https://api.openstreetmap.org/api/0.6/map.json?bbox=-51.2306%2C-30.0333%2C-51.2301%2C-30.0329",
  "way_count": 8
}
```

### Response fields

| Field | Meaning |
|---|---|
| `attribution` | The Open Database License (ODbL) copyright and attribution notice for the returned map data. |
| `bounds.min_lat` | The southern boundary latitude of the requested area in WGS84 decimal degrees. |
| `count` | The total number of OpenStreetMap elements returned in the `elements` array. |
| `elements[].id` | The unique numeric OpenStreetMap identifier for the node, way, or relation. |
| `elements[].type` | The OpenStreetMap element type, such as 'node', 'way', or 'relation'. |
| `elements[].lat` | The latitude coordinate of a node in WGS84 decimal degrees. |
| `elements[].tags` | A key-value dictionary containing the descriptive OpenStreetMap tags assigned to the element. |
| `elements[].timestamp` | The ISO 8601 UTC timestamp indicating when this element version was last edited. |
| `node_count` | The total count of nodes included in the response. |
| `way_count` | The total count of ways included in the response. |

### Notes

- The bounding box query must span at most 0.25 square degrees and contain no more than 50,000 nodes, or the request fails with an `invalid_input` error.
- Set `include_untagged` to `false` to omit intermediate geometry nodes without tags from the `elements` array.
- To inspect full edit histories or individual components rather than bounding boxes, use [openstreetmap/element-history](/apis/openstreetmap/element-history) or [openstreetmap/get-element](/apis/openstreetmap/get-element).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/map-bbox.json`](../../../catalog/models/openstreetmap/map-bbox.json) · Store page: https://www.sandbase.ai/model/openstreetmap/map-bbox
