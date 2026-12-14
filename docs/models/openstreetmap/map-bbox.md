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

Download every element in a small bounding box from the OSM API v0.6 (`GET /api/0.6/map.json?bbox=`): all nodes inside, the ways that reference them (with their nodes) and the relations that reference those. Source limits: area at most 0.25 square degrees and at most 50 000 nodes, otherwise the source rejects the request (`invalid_input`). `include_untagged: false` drops nodes without tags from the output (way geometry nodes) to keep it small. Give `bbox`, or a pasted map URL in `url`. The output carries the ODbL `attribution`.

### When to use

A complete dump of a block or plaza for a local database; for category queries over a larger area use `search_elements`.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attribution": "Data © OpenStreetMap contributors, ODbL 1.0. https://www.openstreetmap.org/copyright",
  "bounds": {
    "max_lat": -30.0329,
    "max_lon": -51.2301,
    "min_lat": -30.0333,
    "min_lon": -51.2306
  },
  "count": 10,
  "elements": [
    {
      "changeset": 40770387,
      "id": 4305250709,
      "lat": -30.0330436,
      "lon": -51.2304791,
      "members": null,
      "nodes": null,
      "tags": {
        "natural": "tree"
      },
      "timestamp": "2016-07-15T23:05:16Z",
      "type": "node",
      "uid": 1852029,
      "url": "https://www.openstreetmap.org/node/4305250709",
      "user": "smaprs",
      "version": 1,
      "visible": true
    }
  ],
  "node_count": 61,
  "observed_at_ms": 1790759267160,
  "relation_count": 0,
  "source_url": "https://api.openstreetmap.org/api/0.6/map.json?bbox=-51.2306%2C-30.0333%2C-51.2301%2C-30.0329",
  "way_count": 8
}
```

### Notes

- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/map-bbox.json`](../../../catalog/models/openstreetmap/map-bbox.json) · Store page: https://www.sandbase.ai/model/openstreetmap/map-bbox
