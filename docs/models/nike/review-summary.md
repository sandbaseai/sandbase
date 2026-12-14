# Nike Review Summary API: pricing, parameters and code examples

`nike/review-summary` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Rating histogram and fit/comfort summary for a style; cheaper than paging reviews.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/review-summary"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/review-summary', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/review-summary", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/review-summary", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/review-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |
| `style_code` | string |  | Pattern: ^[A-Z0-9]{6,12}$.  |
| `style_color` | string |  | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$.  |

## Details

The Nike Review Summary API returns aggregated review statistics, including rating distributions and fit, comfort, and recommendation breakdowns. It requires either a product `style_code` or `style_color`, with optional `country` and `language` parameters.

### Use cases

- Displaying overall product ratings and review totals on an e-commerce catalog page without fetching individual review texts.
- Showing fit accuracy indicators (such as 'Runs Small' or 'True to Size') on shoe product detail pages.
- Evaluating aggregate customer sentiment and comfort scores for specific Nike footwear models.
- Comparing review volumes between direct product variants and related styles across a product line.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/review-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"style_code": "IV6045"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Country. |
| `language` | string | No | Language. |
| `style_code` | string | No | Pattern: ^[A-Z0-9]{6,12}$. |
| `style_color` | string | No | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "average_rating": 4.8,
  "country": "US",
  "dimensions": [
    {
      "average": 1,
      "label": "How did this product fit?",
      "values": [
        {
          "count": 24,
          "label": "Runs Small"
        }
      ]
    }
  ],
  "direct_reviews": 64,
  "language": "en",
  "observed_at_ms": 1797262604677,
  "ratings": [
    {
      "count": 25,
      "rating": 1
    }
  ],
  "related_reviews": 2503,
  "style_code": "IV6045",
  "title": "Air Jordan 1 Low Men's Shoes",
  "total_reviews": 2567
}
```

### Response fields

| Field | Meaning |
|---|---|
| `average_rating` | The overall mean review score for the product, represented as a float out of 5. |
| `dimensions[].label` | The specific survey question asked to reviewers regarding attributes like fit, comfort, or recommendation. |
| `dimensions[].average` | The numerical average score for the dimensional attribute, or null if the metric is categorical. |
| `dimensions[].values[].count` | The number of respondents who selected a particular answer choice for that dimension. |
| `direct_reviews` | The total count of reviews submitted specifically for the requested style or colorway. |
| `related_reviews` | The count of reviews shared across related styles or variants within the product family. |
| `ratings[].count` | The number of submitted reviews corresponding to a specific star rating level. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the review data was recorded. |
| `total_reviews` | The combined count of direct and related customer reviews. |

### Notes

- The `style_code` must match the pattern `^[A-Z0-9]{6,12}$`, while `style_color` requires a hyphenated suffix matching `^[A-Z0-9]{6,12}-[0-9]{3}$`.
- This endpoint provides aggregated metrics in a single payload without pagination; to read individual reviewer comments, query [nike/reviews](/apis/nike/reviews).
- Product metadata such as titles can be cross-referenced with catalog details via [nike/product](/apis/nike/product).
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/review-summary.json`](../../../catalog/models/nike/review-summary.json) · Store page: https://www.sandbase.ai/model/nike/review-summary
