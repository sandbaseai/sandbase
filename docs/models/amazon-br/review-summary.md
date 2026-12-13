# Amazon Brazil Review Summary API: pricing, parameters and code examples

`amazon-br/review-summary` · data API · Amazon Brazil · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get the review summary the public Amazon.com.br product page shows: average rating, rating count, the 5-to-1 star histogram and the top reviews on the page (text, stars, date, verified buy).

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "amazon-br/review-summary"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('amazon-br/review-summary', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("amazon-br/review-summary", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "amazon-br/review-summary", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/amazon-br/review-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp\|gp/product)/[A-Za-z0-9]{10}(?:[/?#]\|$).  |
| `asin` | string |  | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$.  |

## Details

This API retrieves customer review summaries from Amazon.com.br product pages, including the overall rating, total review count, star distribution breakdown, and the top featured reviews. It requires either a 10-character ASIN or a canonical Amazon Brazil product URL. It extracts data only from the public product detail page and does not paginate full review listings.

### Use cases

- Displaying verified buyer feedback and star ratings on external product comparison pages.
- Tracking shifts in customer satisfaction and star rating distributions for competitor products in Brazil.
- Evaluating sentiment and recurring issues mentioned in top customer reviews for catalog optimization.
- Auditing product rating counts before onboarding third-party items to a sales platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/amazon-br/review-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `asin` | string | No | Amazon.com.br ASIN, or ISBN-10 for books. Pattern: ^[A-Za-z0-9]{10}$. |
| `url` | string | No | HTTPS amazon.com.br /dp/ASIN or /gp/product/ASIN URL. Supply this or asin. Pattern: ^https://(?:www\.)?amazon\.com\.br/(?:[^?#]*/)?(?:dp/gp/product)/[A-Za-z0-9]{10}(?:[/?#]/$). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "bdab832091d5e5f8b91d6df1962f62fd06e9c531f1b79e91ea8621c96f84108a",
      "capability": "products/review_summary",
      "error": {
        "code": "missing_option",
        "message": "products/review_summary requires one of asin or url.",
        "status": 400
      },
      "feedbackRef": "ag2YBaKXS_Q",
      "feedbackToken": "v1.WyJiZGFiODMyMDkxZDVlNWY4YjkxZDZkZjE5NjJmNjJmZDA2ZTljNTMxZjFiNzllOTFlYTg2MjFjOTZmODQxMDhhIiwiYW1hem9uLWNvbS1iciIsInByb2R1Y3RzL3Jldmlld19zdW1tYXJ5IiwxNzk3MT...",
      "provider": "amazon-com-br"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | A unique internal tracking hash for the request execution. |
| `alexandria[].capability` | The specific operation executed, such as products/review_summary. |
| `alexandria[].provider` | The target domain identifier, set to amazon-com-br. |
| `alexandria[].error.code` | Machine-readable error identifier indicating failure causes, such as missing_option. |
| `alexandria[].error.message` | Human-readable description explaining the error and parameter requirements. |
| `alexandria[].error.status` | HTTP status code integer representing the error state, such as 400. |
| `alexandria[].feedbackRef` | Short reference string used to report or track issues with this specific execution. |

### Notes

- Requests require either 'asin' (a 10-character alphanumeric code or ISBN-10) or 'url' (a standard amazon.com.br product page URL).
- Only the primary review summary and top featured reviews shown directly on the product detail page are returned; full paginated review lists are not accessible.
- To retrieve core product details such as title, images, and category metadata, use [amazon-br/product](/apis/amazon-br/product).
- Data comes from Amazon Brazil and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/amazon-br/review-summary.json`](../../../catalog/models/amazon-br/review-summary.json) · Store page: https://www.sandbase.ai/model/amazon-br/review-summary
