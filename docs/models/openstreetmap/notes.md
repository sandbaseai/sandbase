# OpenStreetMap Notes API: pricing, parameters and code examples

`openstreetmap/notes` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find open data-quality reports in an area before or after importing it.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/notes", "bbox": "min_lon,min_lat,max_lon,max_lat"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/notes', {'bbox': 'min_lon,min_lat,max_lon,max_lat'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openstreetmap/notes", {
  "bbox": "min_lon,min_lat,max_lon,max_lat"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openstreetmap/notes", sandbase.Params{
	"bbox": "min_lon,min_lat,max_lon,max_lat",
})
```

Same call via the path form: `POST /v1/api/openstreetmap/notes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bbox` | string | yes | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$.  |
| `limit` | number |  | Limit.  |
| `closed_days` | number |  | Days since closure for closed notes to be included; 0 only open notes, -1 all.  |

## Details

Map notes (user-reported problems) in a bounding box from the OSM API v0.6 (`GET /api/0.6/notes.json?bbox=`): position, status, creation date and the comment thread. `closed_days` controls how long ago a closed note may have been closed to still appear (0 = open notes only, -1 = all). Source limit: bbox area at most 25 square degrees.

### When to use

Find open data-quality reports in an area before or after importing it.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/notes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbox": "min_lon,min_lat,max_lon,max_lat"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bbox` | string | Yes | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$. |
| `closed_days` | number | No | Days since closure for closed notes to be included; 0 only open notes, -1 all. |
| `limit` | number | No | Limit. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 5,
  "notes": [
    {
      "api_url": "https://www.openstreetmap.org/api/0.6/notes/5005694.json",
      "comments": [
        {
          "action": "opened",
          "date": "2025-10-14 12:51:41 UTC",
          "text": "THEATRO SÃO PEDRO\n",
          "uid": null,
          "user": null,
          "user_url": null
        }
      ],
      "date_closed": "2026-05-01 13:34:27 UTC",
      "date_created": "2025-10-14 12:51:41 UTC",
      "id": 5005694,
      "lat": -30.0319076,
      "lon": -51.2303826,
      "status": "closed",
      "url": "https://www.openstreetmap.org/note/5005694"
    }
  ],
  "observed_at_ms": 1790759373666,
  "source_url": "https://www.openstreetmap.org/api/0.6/notes.json?bbox=-51.232%2C-30.034%2C-51.229%2C-30.0315&limit=5&closed=-1"
}
```

### Notes

- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/notes.json`](../../../catalog/models/openstreetmap/notes.json) · Store page: https://www.sandbase.ai/model/openstreetmap/notes
