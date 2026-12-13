# OpenStreetMap Changesets API: pricing, parameters and code examples

`openstreetmap/changesets` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

See who edited an area recently and with which tools; auditing a local copy.

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "87506e1cc17309bc1c473489c8855f7a9d6e6209bd6b23b909a0a2248daa8251",
      "capability": "places/changesets",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide `bbox` and/or `display_name`",
        "status": 400
      },
      "feedbackRef": "aseIcLUBaY6",
      "feedbackToken": "v1.WyI4NzUwNmUxY2MxNzMwOWJjMWM0NzM0ODljODg1NWY3YTlkNmU2MjA5YmQ2YjIzYjkwOWEwYTIyNDhkYWE4MjUxIiwib3BlbnN0cmVldG1hcC1vcmciLCJwbGFjZXMvY2hhbmdlc2V0cyIsMTc5NzE2Nz...",
      "provider": "openstreetmap-org",
      "providerRequestId": "d95fb4fa-802b-45f5-b4cd-02caf687a87a",
      "workflowRunId": "d95fb4fa-802b-45f5-b4cd-02caf687a87a"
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
Machine-readable: [`catalog/models/openstreetmap/changesets.json`](../../../catalog/models/openstreetmap/changesets.json) · Store page: https://www.sandbase.ai/model/openstreetmap/changesets
