# CarGurus Suggest Vehicles API: pricing, parameters and code examples

`cargurus/suggest-vehicles` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

To turn a vehicle name typed by a user into the entity_id / make_model_trim_paths that search_listings and model_owner_reviews take.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/suggest-vehicles", "query": "toyota cam"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/suggest-vehicles', {'query': 'toyota cam'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/suggest-vehicles", {
  "query": "toyota cam"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/suggest-vehicles", sandbase.Params{
	"query": "toyota cam",
})
```

Same call via the path form: `POST /v1/api/cargurus/suggest-vehicles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string | yes | Free text, at least 2 characters, e.g. 'toyota cam', 'f-150', 'civic si'.  |
| `new_or_used` | string |  | Inventory the suggestions are drawn from. Default USED.  |

## Details

This API resolves raw text queries into standardized CarGurus vehicle make, model, and trim suggestions. It requires a text query of at least two characters and accepts an optional parameter to filter inventory by new or used status.

### Use cases

- Power an autocomplete dropdown that displays vehicle matches as a user types into a search box.
- Resolve user-typed vehicle strings into valid entity IDs and path identifiers required by [cargurus/search-listings](/apis/cargurus/search-listings).
- Map informal or partial model names to precise trim identifiers for querying [cargurus/model-owner-reviews](/apis/cargurus/model-owner-reviews).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/suggest-vehicles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "toyota cam"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `new_or_used` | string | No | Inventory the suggestions are drawn from. Default USED. |
| `query` | string | Yes | Free text, at least 2 characters, e.g. 'toyota cam', 'f-150', 'civic si'. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 50,
  "new_or_used": "USED",
  "observed_at_ms": 1797150536113,
  "query": "toyota cam",
  "source_url": "https://www.cargurus.com/api/vehicle-discovery-service/v2/search/suggestions?query=toyota+cam&countryCode=UNITED_STATES&locale=en_US&newOrUsed=USED&origin=SR...",
  "suggestions": [
    {
      "entity_id": "d292",
      "label": "Toyota Camry",
      "make_model_trim_paths": [
        "m7/d292"
      ],
      "trim_name": null,
      "type": "MakeModel"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of vehicle suggestions returned for the search query. |
| `new_or_used` | The inventory category used to generate suggestions, such as 'USED'. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the query was executed. |
| `query` | The input text query evaluated by the suggestion service. |
| `source_url` | The full upstream CarGurus discovery endpoint URL and query parameters used to fetch the data. |
| `suggestions[].entity_id` | The CarGurus ontology identifier for the resolved make, model, or trim entity. |
| `suggestions[].label` | The human-readable display name of the suggested vehicle, model, or trim. |
| `suggestions[].make_model_trim_paths[]` | Hierarchical path strings representing make, model, and trim associations used in listing search filters. |
| `suggestions[].trim_name` | The specific trim name when the suggestion represents a trim variant, or null for general models. |
| `suggestions[].type` | The classification level of the suggestion, such as 'MakeModel' or 'MakeModelTrim'. |

### Notes

- The `query` parameter requires a string of at least 2 characters.
- The `new_or_used` parameter defaults to 'USED' if omitted from the request.
- Entity IDs and path strings returned in `suggestions[].make_model_trim_paths` can be passed directly to [cargurus/search-listings](/apis/cargurus/search-listings) to filter inventory.
- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/suggest-vehicles.json`](../../../catalog/models/cargurus/suggest-vehicles.json) · Store page: https://www.sandbase.ai/model/cargurus/suggest-vehicles
