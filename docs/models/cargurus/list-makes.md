# CarGurus List Makes API: pricing, parameters and code examples

`cargurus/list-makes` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To enumerate makes or find a make's id for list_models and search_listings.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/list-makes"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/list-makes', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/list-makes", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/list-makes", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cargurus/list-makes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `new_or_used` | string |  | Default USED.  |

## Details

This endpoint returns a catalog of vehicle manufacturers available on CarGurus, including manufacturer IDs, display names, and logo image URLs. It accepts an optional inventory type parameter to filter results by new or used stock. If no parameters are provided, it defaults to returning makes for used inventory.

### Use cases

- Populating vehicle make dropdowns and filter menus in a search interface.
- Retrieving make IDs to query downstream endpoints like model listings or inventory searches.
- Rendering manufacturer logo badges on an automotive browsing page.
- Auditing available brand coverage across new versus used vehicle inventories.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/list-makes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `new_or_used` | string | No | Default USED. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 124,
  "makes": [
    {
      "image_url": "https://static1.cargurus.com/gfx/reskin/png/acura.png",
      "make_id": "m4",
      "name": "Acura",
      "popular": true
    }
  ],
  "new_or_used": "USED",
  "observed_at_ms": 1797150534519,
  "source_url": "https://www.cargurus.com/api/vehicle-discovery-service/v2/makes?locale=en_US&newOrUsed=USED&origin=SRP&devicePlatform=DESKTOP"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of vehicle makes returned in the list. |
| `makes[]` | Array of manufacturer objects matching the inventory filter. |
| `makes[].make_id` | Unique make identifier formatted as the letter 'm' followed by digits (e.g., 'm4'). |
| `makes[].name` | Display name of the vehicle manufacturer. |
| `makes[].image_url` | Direct URL to the manufacturer's logo image file. |
| `makes[].popular` | Boolean flag indicating whether the manufacturer is flagged as a high-volume or popular brand. |
| `new_or_used` | Inventory category applied to the results, such as 'USED'. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the data was retrieved. |

### Notes

- The request body is optional; the `new_or_used` parameter defaults to `USED` if omitted.
- The response returns the complete list of makes in a single payload without pagination.
- Use the returned `make_id` to query specific models via [cargurus/list-models](/apis/cargurus/list-models) or search inventory via [cargurus/search-listings](/apis/cargurus/search-listings).
- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/list-makes.json`](../../../catalog/models/cargurus/list-makes.json) · Store page: https://www.sandbase.ai/model/cargurus/list-makes
