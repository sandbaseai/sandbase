# OpenStreetMap Changesets API: pricing, parameters and code examples

`openstreetmap/changesets` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

See who edited an area recently and with which tools; auditing a local copy.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/changesets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/changesets', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openstreetmap/changesets", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openstreetmap/changesets", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/openstreetmap/changesets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bbox` | string |  | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$.  |
| `limit` | number |  | Limit.  |
| `closed_only` | boolean |  | Closed only.  |
| `display_name` | string |  | Only changesets by this OSM user.  |

## Details

Recent changesets from the OSM API v0.6 (`GET /api/0.6/changesets.json`), newest first, filtered by bounding box and/or editor display name, optionally closed ones only. Each changeset carries its counts, bbox and tags (comment, created_by, source).

### When to use

See who edited an area recently and with which tools; auditing a local copy.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/changesets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bbox` | string | No | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$. |
| `closed_only` | boolean | No | Closed only. |
| `display_name` | string | No | Only changesets by this OSM user. |
| `limit` | number | No | Limit. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "changesets": [
    {
      "bounds": {
        "max_lat": 50.5238314,
        "max_lon": 4.9503214,
        "min_lat": -32.9240339,
        "min_lon": -60.7119839
      },
      "changes_count": 35,
      "closed_at": "2026-09-22T11:46:51Z",
      "comments_count": 1,
      "created_at": "2026-09-22T11:46:51Z",
      "created_count": 33,
      "deleted_count": 0,
      "id": 189395102,
      "modified_count": 2,
      "open": false,
      "tags": {
        "changesets_count": "9",
        "comment": "#hotosm-project-61518 #UNMappers_Ambassador #UNMappers #Rosario",
        "created_by": "iD 2.41.2",
        "hashtags": "#hotosm-project-61518;#UNMappers_Ambassador;#UNMappers;#Rosario;#ipc",
        "host": "https://tasks.hotosm.org/projects/61518/map/",
        "imagery_used": "Bing Maps Aerial;unknown.geojson",
        "locale": "fr",
        "review_requested": "yes"
      },
      "uid": 23949729,
      "url": "https://www.openstreetmap.org/changeset/189395102",
      "user": "FreDorian-3"
    }
  ],
  "count": 3,
  "observed_at_ms": 1790759386798,
  "source_url": "https://www.openstreetmap.org/api/0.6/changesets.json?bbox=-51.232%2C-30.034%2C-51.229%2C-30.0315&closed=true&limit=3"
}
```

### Notes

- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/changesets.json`](../../../catalog/models/openstreetmap/changesets.json) · Store page: https://www.sandbase.ai/model/openstreetmap/changesets
