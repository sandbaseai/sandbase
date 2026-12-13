# Nike Reviews API: pricing, parameters and code examples

`nike/reviews` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One page of recent public reviews; use review_summary for the histogram, review_photos for images.

## Pricing

- **$0.01 per call** (USD)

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

This API retrieves a paginated list of public customer reviews for Nike merchandise, including fit and comfort ratings. Queries require either a valid style_code or style_color identifier to return results. It also supports optional parameters for pagination, sorting, language, and country targeting.

### Use cases

- Displaying recent customer reviews and sizing feedback on a product details page.
- Analyzing buyer sentiment and common fit issues across different style codes.
- Tracking new user reviews over time to monitor product satisfaction trends.
- Auditing product feedback quality across different regional storefronts and languages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "641a6c89c2581f280e1cf2bb7a5348b2477f9d97b20d60087e13c9dff8359660",
      "capability": "products/reviews",
      "error": {
        "code": "missing_option",
        "message": "products/reviews requires one of style_code or style_color.",
        "status": 400
      },
      "feedbackRef": "aOIaNaZqifa",
      "feedbackToken": "v1.WyI2NDFhNmM4OWMyNTgxZjI4MGUxY2YyYmI3YTUzNDhiMjQ3N2Y5ZDk3YjIwZDYwMDg3ZTEzYzlkZmY4MzU5NjYwIiwibmlrZS1jb20iLCJwcm9kdWN0cy9yZXZpZXdzIiwxNzk3MTY3ODQ4XQ.-ZDf_nD...",
      "provider": "nike-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of responses or execution status objects returned for the query. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier assigned to the execution request. |
| `alexandria[].capability` | Name of the invoked endpoint capability, such as products/reviews. |
| `alexandria[].error.code` | Short machine-readable error classification string. |
| `alexandria[].error.message` | Detailed message explaining the parameter failure or execution error. |
| `alexandria[].error.status` | HTTP status code integer associated with the response. |
| `alexandria[].feedbackToken` | Base64-encoded token string used for telemetry and error tracking. |
| `alexandria[].provider` | Identifier string for the source platform responding to the request. |

### Notes

- Requests require either style_code (6 to 12 alphanumeric characters) or style_color (style code followed by a hyphen and a 3-digit color code).
- Pagination is controlled using count for the page size and offset for the item index, sorted via the sort parameter.
- To obtain aggregate rating scores and review histograms instead of individual entries, query [nike/review-summary](/apis/nike/review-summary).
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/reviews.json`](../../../catalog/models/nike/reviews.json) · Store page: https://www.sandbase.ai/model/nike/reviews
