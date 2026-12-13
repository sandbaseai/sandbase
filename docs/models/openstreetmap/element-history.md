# OpenStreetMap Element History API: pricing, parameters and code examples

`openstreetmap/element-history` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Audit how an element changed over time, or find who last edited it.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/element-history", "id": 10, "type": "node"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/element-history', {'id': 10, 'type': 'node'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openstreetmap/element-history", {
  "id": 10,
  "type": "node"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openstreetmap/element-history", sandbase.Params{
	"id": 10,
	"type": "node",
})
```

Same call via the path form: `POST /v1/api/openstreetmap/element-history` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | number | yes | Numeric OSM element id.  |
| `type` | string | yes | OSM element type.  |

## Details

Every version of one OSM element from the OSM API v0.6 (`GET /api/0.6/{type}/{id}/history.json`), oldest first, with tags, coordinates, changeset and editor per version (deleted versions carry `visible: false`).

### When to use

Audit how an element changed over time, or find who last edited it.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/element-history" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": 10, "type": "node"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | number | Yes | Numeric OSM element id. |
| `type` | string | Yes | OSM element type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "id": 10,
  "observed_at_ms": 1797167851789,
  "source_url": "https://www.openstreetmap.org/api/0.6/node/10/history.json",
  "type": "node",
  "url": "https://www.openstreetmap.org/node/10",
  "version_count": 16,
  "versions": [
    {
      "changeset": 4,
      "id": 10,
      "lat": null,
      "lon": null,
      "members": null,
      "nodes": null,
      "tags": {},
      "timestamp": "2005-04-18T15:12:33Z",
      "type": "node",
      "uid": 143,
      "url": "https://www.openstreetmap.org/node/10",
      "user": "sxpert",
      "version": 1,
      "visible": false
    }
  ]
}
```

### Notes

- Data comes from OpenStreetMap through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/element-history.json`](../../../catalog/models/openstreetmap/element-history.json) · Store page: https://www.sandbase.ai/model/openstreetmap/element-history
