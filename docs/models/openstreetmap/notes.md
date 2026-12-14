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
  -d '{"model": "openstreetmap/notes", "bbox": "-51.232,-30.034,-51.229,-30.0315"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/notes', {'bbox': '-51.232,-30.034,-51.229,-30.0315'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openstreetmap/notes", {
  "bbox": "-51.232,-30.034,-51.229,-30.0315"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openstreetmap/notes", sandbase.Params{
	"bbox": "-51.232,-30.034,-51.229,-30.0315",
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

This API returns user-submitted map notes and issue reports located within a specified geographic area. Each record contains the note's geographic coordinates, resolution status, creation date, and related comment thread. Queries require a bounding box in WGS84 decimal degrees, with optional parameters to filter by closed status or limit the result count.

### Use cases

- Checking for reported map defects or missing roads before importing map features into a local dataset.
- Prioritizing ground survey and field verification routes based on clusters of open community notes.
- Auditing unresolved user complaints across a specific city or regional bounding box.
- Tracking resolution history and mapper discussions for reported navigational errors.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/notes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbox": "-51.232,-30.034,-51.229,-30.0315"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bbox` | string | Yes | Bounding box `min_lon,min_lat,max_lon,max_lat` (left,bottom,right,top) in WGS84 decimal degrees, the OSM API convention. Pattern: ^\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*,\s*-?\d+(\.\d+)?\s*$. |
| `closed_days` | number | No | Days since closure for closed notes to be included; 0 only open notes, -1 all. |
| `limit` | number | No | Limit. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 1,
  "notes": [
    {
      "api_url": "https://www.openstreetmap.org/api/0.6/notes/3377321.json",
      "comments": [
        {
          "action": "opened",
          "date": "2022-09-28 14:14:50 UTC",
          "text": "Antiga Provedoria Real",
          "uid": null,
          "user": null,
          "user_url": null
        }
      ],
      "date_closed": null,
      "date_created": "2022-09-28 14:14:50 UTC",
      "id": 3377321,
      "lat": -30.0338419,
      "lon": -51.2300742,
      "status": "open",
      "url": "https://www.openstreetmap.org/note/3377321"
    }
  ],
  "observed_at_ms": 1797262632489,
  "source_url": "https://www.openstreetmap.org/api/0.6/notes.json?bbox=-51.232%2C-30.034%2C-51.229%2C-30.0315&limit=100&closed=7"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of map notes returned in the query response. |
| `notes[].id` | Unique numerical identifier for the note. |
| `notes[].status` | Current state of the note, such as "open" or "closed". |
| `notes[].lat` | Latitude coordinate of the note marker in WGS84 decimal degrees. |
| `notes[].lon` | Longitude coordinate of the note marker in WGS84 decimal degrees. |
| `notes[].date_created` | Date and time the note was initially submitted, formatted as a UTC string. |
| `notes[].date_closed` | Date and time the note was marked resolved, or null if the note is still open. |
| `notes[].comments[].action` | Activity associated with the comment entry, such as "opened", "commented", or "closed". |
| `notes[].comments[].text` | The text content posted by the user explaining the issue or update. |

### Notes

- The `bbox` parameter requires four comma-separated coordinates in `min_lon,min_lat,max_lon,max_lat` order and cannot exceed an area of 25 square degrees.
- Use `closed_days` to control closed note visibility: set to `0` to return only open notes, or `-1` to include all closed notes regardless of when they were resolved.
- To extract raw map features like roads and buildings within the same area instead of user notes, use [openstreetmap/map-bbox](/apis/openstreetmap/map-bbox).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/notes.json`](../../../catalog/models/openstreetmap/notes.json) · Store page: https://www.sandbase.ai/model/openstreetmap/notes
