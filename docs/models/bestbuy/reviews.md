# Best Buy Reviews API: pricing, parameters and code examples

`bestbuy/reviews` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Page through all customer reviews of one Best Buy US product (SKU or product/review URL), 20 per source page, via the endpoint Best Buy's own review pages call.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/reviews"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/reviews', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/reviews", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/reviews", sandbase.Params{})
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

Page through all customer reviews of one Best Buy US product (SKU or product/review URL), 20 per source page, via the endpoint Best Buy's own review pages call. Each review: stable review_id, 1-5 rating, title, text, author display name, submitted_at (ISO 8601), verified_purchase, incentivized, recommended, helpful/unhelpful votes, pros/cons, attribute ratings, photo URLs and the purchased variant. Also total_reviews, average_rating and the 1-5 star rating_distribution. sort: newest (default), oldest, most_helpful, highest, lowest, relevant. Pass next_cursor back as cursor until it is null to read every review (pages=1-10 fetches that many source pages per call). Incremental sync: sort=newest and stop at the first review_id or submitted_at already stored; for a backfill under live writes prefer sort=oldest, whose offsets do not shift when new reviews arrive.

### When to use

Page through all customer reviews of one Best Buy US product (SKU or product/review URL), 20 per source page, via the endpoint Best Buy's own review pages call. Each review: stable review_id, 1-5 rating, title, text, author display name, submitted_at (ISO 8601), verified_purchase, incentivized, recommended, helpful/unhelpful votes, pros/cons, attribute ratings, photo URLs and the purchased variant. Also total_reviews, average_rating and the 1-5 star rating_distribution. sort: newest (default), oldest, most_helpful, highest, lowest, relevant. Pass next_cursor back as cursor until it is null to read every review (pages=1-10 fetches that many source pages per call). Incremental sync: sort=newest and stop at the first review_id or submitted_at already stored; for a backfill under live writes prefer sort=oldest, whose offsets do not shift when new reviews arrive.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "average_rating": 4.7,
  "country": "US",
  "next_cursor": "bb1.6507524.newest.2",
  "observed_at_ms": 1791504000000,
  "page": 1,
  "page_size": 20,
  "pages_fetched": 1,
  "rating_distribution": [
    {
      "count": 560,
      "stars": 5
    }
  ],
  "recommended_percent": 96,
  "reviews": [
    {
      "author": "Joe7",
      "brand_response_count": 0,
      "comment_count": 0,
      "cons": [],
      "days_of_ownership": 47,
      "helpful_votes": 0,
      "incentivized": true,
      "photo_count": 0,
      "photo_urls": [],
      "pros": [],
      "rating": 5,
      "recommended": true,
      "review_id": "749a2e5b-9d50-38e1-a2ad-81f324dfba46",
      "secondary_ratings": [],
      "submitted_at": "2026-10-07T11:44:26.000-05:00",
      "text": "Will recommend cheap options compare with other models",
      "title": "Better than i thought",
      "unhelpful_votes": 0,
      "variant_name": null,
      "variant_sku": null,
      "verified_purchase": true
    }
  ],
  "sku": "6507524",
  "sort": "newest",
  "source_url": "https://www.bestbuy.com/ugc/v2/reviews?page=1&pageSize=20&sku=6507524&sort=MOST_RECENT",
  "total_pages": 34,
  "total_reviews": 670,
  "verified_purchase_count": 659
}
```

### Notes

- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/reviews.json`](../../../catalog/models/bestbuy/reviews.json) · Store page: https://www.sandbase.ai/model/bestbuy/reviews
