# Best Buy Review Summary API: pricing, parameters and code examples

`bestbuy/review-summary` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get the displayed rating and count; individual review text is not included.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/review-summary", "sku": "6507524"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/review-summary', {'sku': '6507524'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/review-summary", {
  "sku": "6507524"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/review-summary", sandbase.Params{
	"sku": "6507524",
})
```

Same call via the path form: `POST /v1/api/bestbuy/review-summary` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sku` | string | yes | Pattern: ^[0-9]{6,8}$.  |

## Details

This API retrieves aggregate review metrics, including the displayed average star rating and total review count, for a specific product. It requires a single Best Buy SKU as an input parameter. Individual review text and author comments are omitted from the response.

### Use cases

- Displaying star ratings and review counts on product listing cards or category pages.
- Tracking shifts in customer satisfaction and total feedback volume for a catalog over time.
- Filtering inventory databases based on minimum rating thresholds and review volume.
- Auditing product reputation quickly without retrieving large payloads of full review bodies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/review-summary" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sku": "6507524"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sku` | string | Yes | Pattern: ^[0-9]{6,8}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "observed_at_ms": 1797150526459,
  "sku": "6507524",
  "summary": {
    "rating": 4.7,
    "review_count": 554,
    "syndicated": []
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `country` | Two-letter ISO country code representing the regional store location. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the review summary data was fetched. |
| `sku` | The unique numerical product identifier provided in the request. |
| `summary` | Object containing the aggregated review scores and counts. |
| `summary.rating` | Average user rating score for the item, typically presented on a 1.0 to 5.0 scale. |
| `summary.review_count` | Total count of reviews submitted for the product. |
| `summary.syndicated` | List of syndicated review entries or source metadata contributing to the total count. |

### Notes

- The `sku` parameter must be a string consisting of 6 to 8 digits.
- This endpoint returns only top-level summary counts; use [bestbuy/reviews](/apis/bestbuy/reviews) to retrieve full review bodies and individual user comments.
- Combine this data with [bestbuy/product](/apis/bestbuy/product) to display ratings alongside full product specifications.
- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/review-summary.json`](../../../catalog/models/bestbuy/review-summary.json) · Store page: https://www.sandbase.ai/model/bestbuy/review-summary
