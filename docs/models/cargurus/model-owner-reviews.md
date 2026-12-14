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

Latest owner reviews for one CarGurus model (entity id d<n>) as the site shows them. The site no longer serves the rating summary, so total_ratings, average_rating and rating_counts are null and ratings_by_year is empty unless it returns. A model the site does not know is not_found.

### When to use

Research on a model's owner satisfaction, keyed by the model_id of a search result or suggestion.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "average_rating": null,
  "count": 5,
  "entity_id": "d292",
  "observed_at_ms": 1794096000000,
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

### Notes

- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/model-owner-reviews.json`](../../../catalog/models/cargurus/model-owner-reviews.json) · Store page: https://www.sandbase.ai/model/cargurus/model-owner-reviews
