# Best Buy Reviews API (bestbuy/reviews): pricing, parameters and code examples

`bestbuy/reviews` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/best-buy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=bestbuy%2Freviews#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Page through all customer reviews of one Best Buy US product (SKU or product/review URL), 20 per source page, via the endpoint Best Buy's own review pages call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=bestbuy%2Freviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=bestbuy%2Freviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/reviews", "sku": "6507524"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/reviews', {'sku': '6507524'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("bestbuy/reviews", {
  "sku": "6507524"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "bestbuy/reviews", sandbase.Params{
		"sku": "6507524",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/bestbuy/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sku` | string |  | Best Buy SKU, the same id the other functions take. Supply this or url. Pattern: ^[0-9]{6,8}$.  |
| `url` | string |  | https://www.bestbuy.com product or reviews URL carrying the SKU (skuId query or the numeric path segment). Supply this or sku.  |
| `sort` | string |  | Review order; newest when omitted. Must match the sort of a supplied cursor.  |
| `pages` | number |  | Source pages (20 reviews each) to fetch in this call; 1 when omitted.  |
| `cursor` | string |  | Opaque next_cursor from the previous call for the same product and sort. Omit for the first page.  |

## Details

The Best Buy Reviews API retrieves paginated customer reviews, rating distributions, and aggregate scores for a specific Best Buy US product. It requires either a numeric product SKU or a full Best Buy product or reviews URL. Results include detailed review metadata such as submission timestamps, verified purchase tags, reviewer ratings, and feedback text.

### Use cases

- Track new customer feedback and sentiment trends over time for specific retail products.
- Backfill an archive of historical product reviews and star ratings using sequential pagination.
- Filter customer feedback to isolate verified purchase reviews from unverified or incentivized submissions.
- Monitor user-reported pros, cons, and ownership duration to identify common product defects or strengths.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sku": "6507524"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Opaque next_cursor from the previous call for the same product and sort. Omit for the first page. |
| `pages` | number | No | Source pages (20 reviews each) to fetch in this call; 1 when omitted. |
| `sku` | string | No | Best Buy SKU, the same id the other functions take. Supply this or url. Pattern: ^[0-9]{6,8}$. |
| `sort` | string | No | Review order; newest when omitted. Must match the sort of a supplied cursor. |
| `url` | string | No | https://www.bestbuy.com product or reviews URL carrying the SKU (skuId query or the numeric path segment). Supply this or sku. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "average_rating": 4.7,
  "country": "US",
  "next_cursor": "bb1.6507524.newest.2",
  "observed_at_ms": 1797262357384,
  "page": 1,
  "page_size": 20,
  "pages_fetched": 1,
  "rating_distribution": [
    {
      "count": 464,
      "stars": 5
    }
  ],
  "recommended_percent": 95,
  "reviews": [
    {
      "author": "JIMMYE",
      "brand_response_count": 0,
      "comment_count": 0,
      "cons": [],
      "days_of_ownership": 181,
      "helpful_votes": 0,
      "incentivized": true,
      "photo_count": 0,
      "photo_urls": [],
      "pros": [],
      "rating": 5,
      "recommended": true,
      "review_id": "7d752178-6efd-3f1b-8a1c-3e40703dc429",
      "secondary_ratings": [],
      "submitted_at": "2026-12-13T16:57:16.000-06:00",
      "text": "My son loves this phone.  The setup was fast and easy.",
      "title": "Amazing phone",
      "unhelpful_votes": 0,
      "variant_name": null,
      "variant_sku": null,
      "verified_purchase": true
    }
  ],
  "sku": "6507524",
  "sort": "newest",
  "source_url": "https://www.bestbuy.com/ugc/v2/reviews?page=1&pageSize=20&sku=6507524&sort=MOST_RECENT",
  "total_pages": 28,
  "total_reviews": 557,
  "verified_purchase_count": 555
}
```

### Response fields

| Field | Meaning |
|---|---|
| `sku` | The unique 6- to 8-digit Best Buy product identifier. |
| `average_rating` | The overall average customer rating on a 1.0 to 5.0 scale. |
| `total_reviews` | The total number of customer reviews submitted for the product. |
| `rating_distribution[].stars` | The star rating tier represented in the breakdown, ranging from 1 to 5. |
| `rating_distribution[].count` | The total count of reviews assigned to that specific star rating. |
| `reviews[].review_id` | A stable UUID string uniquely identifying the individual customer review. |
| `reviews[].submitted_at` | The review submission timestamp formatted as an ISO 8601 string with timezone offset. |
| `reviews[].rating` | The integer score from 1 to 5 assigned by the reviewer. |
| `reviews[].verified_purchase` | A boolean indicating whether Best Buy confirmed the reviewer purchased the product. |
| `next_cursor` | An opaque string used to retrieve the next page of reviews; returns null when no more pages exist. |

### Notes

- Specify either a 6- to 8-digit `sku` or a full Best Buy `url` containing the SKU.
- Paginate through results by passing the returned `next_cursor` into subsequent requests, or retrieve up to 10 source pages (200 reviews) in a single request using the `pages` parameter.
- Use `sort=newest` to poll for recent reviews until an existing `review_id` is encountered, or use `sort=oldest` for historical backfills to prevent offset shifting from incoming reviews.
- To retrieve high-level rating aggregates without fetching individual review entries, use [bestbuy/review-summary](review-summary.md).
- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/reviews.json`](../../../catalog/models/bestbuy/reviews.json) · Store page: https://www.sandbase.ai/model/bestbuy/reviews
