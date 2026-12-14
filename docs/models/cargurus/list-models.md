# CarGurus List Models API: pricing, parameters and code examples

`cargurus/list-models` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After list_makes or suggest_vehicles, to pick the model entity_id for search_listings or model_owner_reviews.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/list-models", "make_id": "m7"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/list-models', {'make_id': 'm7'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/list-models", {
  "make_id": "m7"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/list-models", sandbase.Params{
	"make_id": "m7",
})
```

Same call via the path form: `POST /v1/api/cargurus/list-models` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `make_id` | string | yes | Make ontology id, e.g. m7 (Toyota); the bare number 7 is accepted too. Pattern: ^m?[0-9]{1,9}$.  |
| `new_or_used` | string |  | Default USED.  |

## Details

This API returns the vehicle models associated with a specific make on CarGurus, including their model ontology IDs and categorization. It requires a make identifier and accepts an optional inventory condition parameter. The output provides the necessary identifiers to filter vehicle listings and reviews.

### Use cases

- Populating model selection dropdowns after a user selects a vehicle make.
- Obtaining model ontology IDs to pass into [cargurus/search-listings](/apis/cargurus/search-listings).
- Filtering and displaying vehicle models flagged as popular for a brand.
- Resolving model identifiers required to query [cargurus/model-owner-reviews](/apis/cargurus/model-owner-reviews).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/list-models" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"make_id": "m7"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `make_id` | string | Yes | Make ontology id, e.g. m7 (Toyota); the bare number 7 is accepted too. Pattern: ^m?[0-9]{1,9}$. |
| `new_or_used` | string | No | Default USED. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 71,
  "make_id": "m7",
  "models": [
    {
      "make_model_trim_paths": [
        "m7"
      ],
      "model_id": "d290",
      "name": "4Runner",
      "popular": true
    }
  ],
  "new_or_used": "USED",
  "observed_at_ms": 1797150534871,
  "source_url": "https://www.cargurus.com/api/vehicle-discovery-service/v2/makes/7/models?locale=en_US&newOrUsed=USED&origin=SRP&devicePlatform=DESKTOP"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | Total number of vehicle models returned for the make. |
| `make_id` | The make ontology identifier, formatted as an 'm' prefix followed by digits. |
| `models[]` | List of vehicle models matching the make and inventory condition. |
| `models[].model_id` | Ontology identifier for the model, formatted as a 'd' prefix followed by digits. |
| `models[].name` | Display name of the vehicle model. |
| `models[].popular` | Boolean flag indicating whether the model is marked as popular. |
| `models[].make_model_trim_paths[]` | Ontology hierarchy path strings containing make and model identifiers. |
| `new_or_used` | The inventory filter applied to the request, defaulting to USED. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the data was retrieved. |

### Notes

- The make_id parameter accepts either the full ontology string (such as m7) or the numeric identifier alone (such as 7).
- Passing an unmapped or nonexistent make_id returns a not found response.
- Make identifiers can be obtained beforehand using [cargurus/list-makes](/apis/cargurus/list-makes) or [cargurus/suggest-vehicles](/apis/cargurus/suggest-vehicles).
- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/list-models.json`](../../../catalog/models/cargurus/list-models.json) · Store page: https://www.sandbase.ai/model/cargurus/list-models
