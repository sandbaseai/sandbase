# Nike Reviews API: pricing, parameters and code examples

`nike/reviews` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One page of recent public reviews; use review_summary for the histogram, review_photos for images.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/reviews"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/reviews', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/reviews", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/reviews", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort.  |
| `count` | number |  | Count.  |
| `offset` | number |  | Offset.  |
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |
| `style_code` | string |  | Pattern: ^[A-Z0-9]{6,12}$.  |
| `style_color` | string |  | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$.  |

## Details

The Nike Reviews API retrieves a paginated list of public customer reviews, ratings, fit/comfort feedback, and attached media for a given Nike product. It requires a product identifier such as a style code or style-color code, along with optional parameters to control pagination, locale, and sorting.

### Use cases

- Auditing customer sentiment and sizing accuracy across specific footwear or apparel models.
- Displaying recent user reviews and user-submitted photos on external product catalog pages.
- Tracking whether review submissions were incentivized or include verified customer media.
- Monitoring customer feedback trends over time across different regional storefronts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"style_code": "IV6045"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | Count. |
| `country` | string | No | Country. |
| `language` | string | No | Language. |
| `offset` | number | No | Offset. |
| `sort` | string | No | Sort. |
| `style_code` | string | No | Pattern: ^[A-Z0-9]{6,12}$. |
| `style_color` | string | No | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 10,
  "country": "US",
  "includes_related": true,
  "language": "en",
  "next_offset": 10,
  "observed_at_ms": 1797262604982,
  "offset": 0,
  "reviews": [
    {
      "created_at_ms": 1796837485000,
      "dimensions": [
        {
          "label": "How did this product fit?",
          "labels": [
            "Runs Small"
          ],
          "value": 1
        }
      ],
      "down_votes": 0,
      "id": "1763372",
      "incentivized": false,
      "locale": "en_US",
      "media": [],
      "product_style_code": "553558",
      "product_url": "https://www.nike.com/t/air-jordan-1-low-mens-shoes-w9HO9jOz/553558-039?nikemt=true",
      "rating": 5,
      "text": "Jordan 1 low tops are always great. The fit nicely, are comfortable and stylish! I got this pair to be Christmas shoes since they have a nice dark pine tree ...",
      "title": "Air Jordan 1 low tops are always great.",
      "up_votes": 0
    }
  ],
  "sort": "RECENT",
  "style_code": "IV6045",
  "total": 2567
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total` | Total count of reviews available for the product across the requested parameters. |
| `next_offset` | The offset value to pass in the next request to fetch the subsequent page of reviews. |
| `reviews[].id` | Unique identifier string for the individual product review. |
| `reviews[].created_at_ms` | Creation timestamp of the review expressed in milliseconds since the Unix epoch. |
| `reviews[].rating` | Numeric star rating assigned by the reviewer, typically on a 1 to 5 scale. |
| `reviews[].text` | Full text body of the customer's written review. |
| `reviews[].dimensions[].label` | Prompt question for qualitative metrics such as product fit or comfort level. |
| `reviews[].dimensions[].value` | Numeric index indicating the reviewer's selected response among the dimension options. |
| `reviews[].incentivized` | Boolean flag indicating whether the review was submitted as part of a promotion or incentive program. |
| `reviews[].media[].image_url` | Direct URL string pointing to an image attached to the review. |

### Notes

- To target a product, provide `style_code` (e.g., 'IV6045') or the combined `style_color` format with a 3-digit colorway suffix (e.g., '553558-039').
- Pagination is handled via `offset` and `count`, with the response returning the next cursor index in `next_offset`.
- For aggregate metrics and rating breakdowns rather than individual review comments, query [nike/review-summary](/apis/nike/review-summary).
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/reviews.json`](../../../catalog/models/nike/reviews.json) · Store page: https://www.sandbase.ai/model/nike/reviews
