# CarGurus Model Owner Reviews API: pricing, parameters and code examples

`cargurus/model-owner-reviews` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Research on a model's owner satisfaction, keyed by the model_id of a search result or suggestion.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/model-owner-reviews", "entity_id": "d292"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/model-owner-reviews', {'entity_id': 'd292'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/model-owner-reviews", {
  "entity_id": "d292"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/model-owner-reviews", sandbase.Params{
	"entity_id": "d292",
})
```

Same call via the path form: `POST /v1/api/cargurus/model-owner-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `entity_id` | string | yes | Model ontology id, e.g. d292 (Toyota Camry). Pattern: ^d[0-9]{1,9}$.  |

## Details

This API retrieves recent CarGurus owner reviews and individual ratings for a specific vehicle model. It requires a single model entity identifier (such as `d292`) obtained from vehicle search or suggestion endpoints. The response includes review texts, author names, review publication timestamps, and vehicle trim details.

### Use cases

- Display authentic driver feedback and sentiment on specific car model detail pages.
- Evaluate common reliability issues or praise across different model years of a vehicle.
- Monitor user satisfaction trends by analyzing individual review ratings and timestamps.
- Enrich vehicle comparison tools with real owner opinions and trim-specific impressions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/model-owner-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"entity_id": "d292"}'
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
  "average_rating": null,
  "count": 5,
  "entity_id": "d292",
  "observed_at_ms": 1797262407870,
  "rating_counts": null,
  "ratings_by_year": [],
  "reviews": [
    {
      "author": "Jaime M",
      "content": "I absolutely love my 2021 Toyota Camry. From the moment I got it, I honestly fell in love with it. The car looks sporty and modern, but at the same time it’s...",
      "posted_at_ms": 1775192895000,
      "rating": 5,
      "review_id": 370050,
      "title": "Review",
      "vehicle": "2021 Toyota SE FWD"
    }
  ],
  "source_url": "https://www.cargurus.com/search/resource/auto-show/user-reviews?entityId=d292",
  "total_ratings": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `entity_id` | The CarGurus model entity identifier matching the request (e.g., 'd292'). |
| `count` | The total number of review entries returned in the `reviews` array. |
| `observed_at_ms` | Unix timestamp in milliseconds indicating when the review data was fetched. |
| `reviews[].review_id` | Unique integer identifier for the specific owner review. |
| `reviews[].author` | Name or handle of the user who submitted the review. |
| `reviews[].rating` | Star rating assigned by the reviewer, typically on a scale from 1 to 5. |
| `reviews[].title` | User-provided headline or title for their review submission. |
| `reviews[].content` | Full text of the owner's written review. |
| `reviews[].posted_at_ms` | Unix timestamp in milliseconds recording when the review was published. |
| `reviews[].vehicle` | Specific model year, make, and trim described by the reviewer. |

### Notes

- The required `entity_id` parameter follows the regex pattern `^d[0-9]{1,9}$` and can be retrieved using [cargurus/suggest-vehicles](/apis/cargurus/suggest-vehicles) or [cargurus/list-models](/apis/cargurus/list-models).
- Model-level summary fields (`average_rating`, `rating_counts`, and `total_ratings`) are currently returned as `null`, and `ratings_by_year` returns an empty array.
- Requesting an unlisted or unrecognized entity identifier returns a `not_found` error.
- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/model-owner-reviews.json`](../../../catalog/models/cargurus/model-owner-reviews.json) · Store page: https://www.sandbase.ai/model/cargurus/model-owner-reviews
