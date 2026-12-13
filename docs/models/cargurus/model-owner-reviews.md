# CarGurus Model Owner Reviews API: pricing, parameters and code examples

`cargurus/model-owner-reviews` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Research on a model's owner satisfaction, keyed by the model_id of a search result or suggestion.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/model-owner-reviews", "entity_id": "t121713"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/model-owner-reviews', {'entity_id': 't121713'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/model-owner-reviews", {
  "entity_id": "t121713"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/model-owner-reviews", sandbase.Params{
	"entity_id": "t121713",
})
```

Same call via the path form: `POST /v1/api/cargurus/model-owner-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `entity_id` | string | yes | Model ontology id, e.g. d292 (Toyota Camry). Pattern: ^d[0-9]{1,9}$.  |

## Details

This API retrieves recent CarGurus owner reviews for a specific vehicle model. Requests require an entity_id parameter corresponding to the model's CarGurus ontology identifier. Aggregated rating summaries and distributions currently return null or empty values.

### Use cases

- Evaluating user satisfaction and sentiment for a specific vehicle model based on real owner reviews.
- Displaying customer feedback on vehicle detail pages alongside listings discovered through cargurus/search-listings.
- Comparing qualitative feedback across competing vehicle models identified via cargurus/list-models.
- Monitoring common mechanical or ergonomic complaints reported by vehicle owners across model years.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/model-owner-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "t121713"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `entity_id` | string | Yes | Model ontology id, e.g. d292 (Toyota Camry). Pattern: ^d[0-9]{1,9}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "3f5dfeaa96df883708b4c90aa5f0c0c644ee95ddc3693e05cc0c750cfe7c4705",
      "capability": "vehicles/model_owner_reviews",
      "error": {
        "code": "invalid_option",
        "message": "cargurus-com/model_owner_reviews: data/entity_id must match pattern \"^d[0-9]{1,9}$\".",
        "status": 400
      },
      "feedbackRef": "aVoZsAhaHF5",
      "feedbackToken": "v1.WyIzZjVkZmVhYTk2ZGY4ODM3MDhiNGM5MGFhNWYwYzBjNjQ0ZWU5NWRkYzM2OTNlMDVjYzBjNzUwY2ZlN2M0NzA1IiwiY2FyZ3VydXMtY29tIiwidmVoaWNsZXMvbW9kZWxfb3duZXJfcmV2aWV3cyIsMT...",
      "provider": "cargurus-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | List containing the execution results and metadata for the requested model review capability. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the execution task. |
| `alexandria[].capability` | Identifier of the specific vendor feature invoked, such as 'vehicles/model_owner_reviews'. |
| `alexandria[].error` | Object containing details if the request failed or if parameters failed validation. |
| `alexandria[].error.code` | Machine-readable error category, such as 'invalid_option'. |
| `alexandria[].error.message` | Human-readable description explaining the reason for the validation or processing failure. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 400 for bad requests. |
| `alexandria[].provider` | Code identifier for the platform handling the data lookup, e.g., 'cargurus-com'. |
| `creditsCost` | Integer indicating the total balance charged for executing the API call. |

### Notes

- The entity_id must strictly match the regex pattern ^d[0-9]{1,9}$ (such as d292 for a Toyota Camry); identifiers starting with other letters will result in a 400 error.
- Model identifiers can be retrieved in advance using [cargurus/list-models](/apis/cargurus/list-models) or [cargurus/suggest-vehicles](/apis/cargurus/suggest-vehicles).
- If the provided entity_id is not recognized by the source, the response status returns as not_found.
- Rating summaries, including total_ratings, average_rating, and rating_counts, are currently returned as null by the underlying source.
- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/model-owner-reviews.json`](../../../catalog/models/cargurus/model-owner-reviews.json) · Store page: https://www.sandbase.ai/model/cargurus/model-owner-reviews
