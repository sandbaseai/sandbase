# Best Buy Reviews API: pricing, parameters and code examples

`bestbuy/reviews` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Page through all customer reviews of one Best Buy US product (SKU or product/review URL), 20 per source page, via the endpoint Best Buy's own review pages call.

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "0f1ee2e4141daed5f265eb391d1f932b1e9af1f88869d7febc57939f0a105b23",
      "capability": "products/reviews",
      "error": {
        "code": "missing_option",
        "message": "products/reviews requires one of sku or url.",
        "status": 400
      },
      "feedbackRef": "aPp8fnRXezT",
      "feedbackToken": "v1.WyIwZjFlZTJlNDE0MWRhZWQ1ZjI2NWViMzkxZDFmOTMyYjFlOWFmMWY4ODg2OWQ3ZmViYzU3OTM5ZjBhMTA1YjIzIiwiYmVzdGJ1eS1jb20iLCJwcm9kdWN0cy9yZXZpZXdzIiwxNzk3MTUwNTI4XQ.gVG...",
      "provider": "bestbuy-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Best Buy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/reviews.json`](../../../catalog/models/bestbuy/reviews.json) · Store page: https://www.sandbase.ai/model/bestbuy/reviews
