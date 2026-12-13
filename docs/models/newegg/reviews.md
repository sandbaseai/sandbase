# Newegg Reviews API: pricing, parameters and code examples

`newegg/reviews` · data API · Newegg · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Every written customer review for a Newegg US item, 100 per page: rating, title, text, pros, cons, public display name, ISO submission time, purchased-from-Newegg flag, helpful votes and photo count, plus the item's…

## Pricing

- **$0.01 per call** (USD)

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

Every written customer review for a Newegg US item, 100 per page: rating, title, text, pros, cons, public display name, ISO submission time, purchased-from-Newegg flag, helpful votes and photo count, plus the item's review total and star distribution. Sort newest, helpful, highest_rating or lowest_rating; page with next_cursor until it is null. For incremental sync use sort newest and stop at the first known review_id, or pass since.

### When to use

Every written customer review for a Newegg US item, 100 per page: rating, title, text, pros, cons, public display name, ISO submission time, purchased-from-Newegg flag, helpful votes and photo count, plus the item's review total and star distribution. Sort newest, helpful, highest_rating or lowest_rating; page with next_cursor until it is null. For incremental sync use sort newest and stop at the first known review_id, or pass since.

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

### Notes

- Data comes from Newegg through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/newegg/reviews.json`](../../../catalog/models/newegg/reviews.json) · Store page: https://www.sandbase.ai/model/newegg/reviews
