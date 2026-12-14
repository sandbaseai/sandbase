# OpenStreetMap Get Element API: pricing, parameters and code examples

`openstreetmap/get-element` · data API · OpenStreetMap · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Detail for an id returned by `search_elements`, `geocode` or `map_bbox`; `full` for a way or boundary geometry.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "openstreetmap/get-element", "id": 10, "type": "node"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('openstreetmap/get-element', {'id': 10, 'type': 'node'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("openstreetmap/get-element", {
  "id": 10,
  "type": "node"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "openstreetmap/get-element", sandbase.Params{
	"id": 10,
	"type": "node",
})
```

Same call via the path form: `POST /v1/api/openstreetmap/get-element` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | number | yes | Numeric OSM element id.  |
| `full` | boolean |  | Also return the nodes of a way, or the nodes and ways of a relation. Not allowed for nodes.  |
| `type` | string | yes | OSM element type.  |

## Details

The OpenStreetMap Get Element API returns metadata, coordinates, tags, and member references for a specific OpenStreetMap element. It requires the numeric element ID and the element type (`node`, `way`, or `relation`). Setting the optional `full` parameter retrieves nested nodes and ways to reconstruct geometries.

### Use cases

- Retrieve complete metadata and coordinate details for an element ID found using [openstreetmap/geocode](/apis/openstreetmap/geocode).
- Fetch all member nodes of a way using the `full` flag to reconstruct its polyline geometry.
- Inspect current key-value tags and user attribution for a known landmark or boundary relation.
- Check the latest changeset and edit timestamp for a specific element retrieved from [openstreetmap/map-bbox](/apis/openstreetmap/map-bbox).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/openstreetmap/get-element" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": 10, "type": "node"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `full` | boolean | No | Also return the nodes of a way, or the nodes and ways of a relation. Not allowed for nodes. |
| `id` | number | Yes | Numeric OSM element id. |
| `type` | string | Yes | OSM element type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "element": {
    "changeset": 144332745,
    "id": 10,
    "lat": 14.2769353,
    "lon": -11.0519163,
    "members": null,
    "nodes": null,
    "tags": {
      "alt_name": "Mamacita",
      "name": "Mamassita",
      "source": "Info of imported schools by http://wiki.openstreetmap.org/wiki/Import_MALI_UNICEF_Education;Bing"
    },
    "timestamp": "2023-11-22T16:21:27Z",
    "type": "node",
    "uid": 12333139,
    "url": "https://www.openstreetmap.org/node/10",
    "user": "RiccardoC00",
    "version": 17,
    "visible": true
  },
  "observed_at_ms": 1797167852116,
  "related": [],
  "source_url": "https://www.openstreetmap.org/api/0.6/node/10.json"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `element.id` | The numeric OpenStreetMap identifier for the element. |
| `element.type` | The element type, which is one of `node`, `way`, or `relation`. |
| `element.lat` | The latitude of the node in decimal degrees. |
| `element.lon` | The longitude of the node in decimal degrees. |
| `element.version` | The current version number of the element. |
| `element.changeset` | The ID of the changeset in which this version of the element was committed. |
| `element.timestamp` | The ISO 8601 UTC timestamp recording when the element was last modified. |
| `element.tags` | A key-value dictionary of descriptive OpenStreetMap tags assigned to the element. |
| `related` | An array of referenced child elements, populated when querying a way or relation with `full` set to true. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the element data was fetched. |

### Notes

- The `full` parameter cannot be set to true when requesting `node` elements; it is only valid for `way` and `relation` types.
- When `full` is set to true on a way or relation, member nodes and ways are returned in the `related` array instead of the main `element` object.
- To inspect the complete edit log and previous versions of an element instead of just the latest state, use [openstreetmap/element-history](/apis/openstreetmap/element-history).
- Data comes from OpenStreetMap and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/openstreetmap/get-element.json`](../../../catalog/models/openstreetmap/get-element.json) · Store page: https://www.sandbase.ai/model/openstreetmap/get-element
