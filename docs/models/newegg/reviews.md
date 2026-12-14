# Newegg Reviews API: pricing, parameters and code examples

`newegg/reviews` · data API · Newegg · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Every written customer review for a Newegg US item, 100 per page: rating, title, text, pros, cons, public display name, ISO submission time, purchased-from-Newegg flag, helpful votes and photo count, plus the item's…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "newegg/reviews", "item_number": "14-932-771R"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('newegg/reviews', {'item_number': '14-932-771R'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("newegg/reviews", {
  "item_number": "14-932-771R"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "newegg/reviews", sandbase.Params{
	"item_number": "14-932-771R",
})
```

Same call via the path form: `POST /v1/api/newegg/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Review order. Use newest for incremental sync: submitted_at is non-increasing across pages.  |
| `since` | string |  | Calendar date (YYYY-MM-DD). With sort newest, returns only reviews submitted on or after it and stops paging at the first older review. Reviews carry a stable review_id for de-duplicating the overlap. Pattern:…  |
| `cursor` | string |  | Opaque `next_cursor` from the previous page. Omit for the first page and keep `sort` unchanged while paging.  |
| `item_number` | string | yes | Newegg item number as used by product: N82E16819113793, 19-113-793 or marketplace 9SIC3DRM4F6818. Marketplace listings return the review pool shared by their product group. Pattern:…  |

## Details

The Newegg Reviews API returns written customer reviews, star distributions, and aggregate ratings for items listed on Newegg US. It requires a Newegg item number, with optional parameters to sort reviews, paginate results, or filter by submission date. Results include review text, pros and cons, helpfulness votes, and submission timestamps.

### Use cases

- Track customer sentiment and recurring product complaints for specific hardware components.
- Perform incremental syncs of new customer feedback by filtering with the most recent submission date.
- Analyze rating distributions and aggregate review scores across competitor products.
- Extract customer-reported pros and cons to identify product strengths and defects.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/newegg/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"item_number": "14-932-771R"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Opaque `next_cursor` from the previous page. Omit for the first page and keep `sort` unchanged while paging. |
| `item_number` | string | Yes | Newegg item number as used by product: N82E16819113793, 19-113-793 or marketplace 9SIC3DRM4F6818. Marketplace listings return the review pool shared by their product group. Pattern: ^[A-Za-z0-9](?:[A-Za-z0-9-]{3,23})[A-Za-z0-9]$. |
| `since` | string | No | Calendar date (YYYY-MM-DD). With sort newest, returns only reviews submitted on or after it and stops paging at the first older review. Reviews carry a stable review_id for de-duplicating the overlap. Pattern: ^\d{4}-\d{2}-\d{2}$. |
| `sort` | string | No | Review order. Use newest for incremental sync: submitted_at is non-increasing across pages. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "average_rating": null,
  "count": 0,
  "has_more": false,
  "item_number": "14-932-771R",
  "next_cursor": null,
  "observed_at_ms": 1797167846066,
  "page": 1,
  "rating_distribution": {
    "1": 0,
    "2": 0,
    "3": 0,
    "4": 0,
    "5": 0
  },
  "rating_only_count": 0,
  "retailer": "newegg",
  "reviews": [],
  "scope": "item",
  "since": null,
  "sort": "newest",
  "source_url": "https://www.newegg.com/product/api/ProductReview",
  "total_ratings": 0,
  "total_reviews": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `item_number` | The Newegg item identifier queried, such as a standard part number or marketplace ID. |
| `average_rating` | The overall mean rating score for the item, or null if no ratings exist. |
| `total_reviews` | The total number of written customer reviews associated with the product. |
| `total_ratings` | The total count of all ratings submitted, including rating-only entries without written reviews. |
| `rating_distribution` | An object breaking down the count of reviews received for each star level from 1 to 5. |
| `reviews` | A list containing individual customer review objects for the requested page. |
| `has_more` | A boolean indicating whether additional pages of reviews are available. |
| `next_cursor` | An opaque string token passed to the cursor parameter to fetch the next page, or null on the final page. |
| `observed_at_ms` | The Unix epoch timestamp in milliseconds when the review data was retrieved. |

### Notes

- Item numbers accept standard Newegg formats (e.g., 14-932-771R or N82E16819113793) as well as marketplace group IDs, which you can look up using the [newegg/product](/apis/newegg/product) API.
- Paginate by setting cursor to the previous response's next_cursor value while keeping the sort parameter consistent until next_cursor returns null.
- For incremental syncs, set sort to newest and provide a since date (YYYY-MM-DD) to stop retrieval at the first older review.
- Data comes from Newegg and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/newegg/reviews.json`](../../../catalog/models/newegg/reviews.json) · Store page: https://www.sandbase.ai/model/newegg/reviews
