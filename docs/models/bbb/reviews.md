# BBB Reviews API: pricing, parameters and code examples

`bbb/reviews` · data API · BBB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

One page (10) of BBB customer reviews for a business identified by profile URL or bbb_id + business_id: star rating, reviewer display name, date, text and business/customer follow-up responses, plus the profile's…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bbb/reviews"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bbb/reviews', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bbb/reviews", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bbb/reviews", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/bbb/reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | HTTPS www.bbb.org/{us\|ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id.  |
| `page` | number |  | Page number, 1 to 100 (10 per page, newest first).  |
| `bbb_id` | string |  | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id.  |
| `country` | string |  | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone.  |
| `business_id` | string |  | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id.  |

## Details

This API retrieves paginated customer reviews and rating summaries for a Better Business Bureau (BBB) profile. A business must be identified either by its full BBB profile URL or by providing both `bbb_id` and `business_id`. Each response returns up to 10 reviews per page, including review text, star ratings, submission dates, and overall rating metrics.

### Use cases

- Monitoring recent customer feedback and star ratings for specific businesses.
- Extracting review text and responses for customer sentiment analysis.
- Auditing overall review volumes and average ratings across multiple vendors.
- Verifying customer feedback history alongside formal dispute data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bbb/reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbb_id": "1296", "business_id": "7039385"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | No | HTTPS www.bbb.org/{us/ca}/<state>/<city>/profile/<category>/<name>-<bbb_id>-<business_id> profile URL (section suffixes such as /complaints are accepted). Provide either url, or bbb_id with business_id. |
| `bbb_id` | string | No | 4-digit BBB office id from search results, e.g. 0825. Provide together with business_id. |
| `business_id` | string | No | Numeric BBB business id from search results, e.g. 90019908. Provide together with bbb_id. |
| `country` | string | No | Accepted for compatibility; bbb.org resolves a profile from bbb_id and business_id alone. |
| `page` | number | No | Page number, 1 to 100 (10 per page, newest first). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bbb_id": "1296",
  "business_id": "7039385",
  "count": 10,
  "has_more": true,
  "name": "Amazon.com",
  "observed_at_ms": 1797262245143,
  "page": 1,
  "page_size": 10,
  "rating": null,
  "reviews": [
    {
      "date": "2026-12-11",
      "display_name": "Johnny C",
      "id": "1296_7039385_898549",
      "responses": [],
      "star_rating": 1,
      "text": "******** company! ***** has screwed me around for weeks about my cameras. Of course outsourcing calls to ***** and the false promises to correct problem."
    }
  ],
  "reviews_summary": {
    "average_star_rating": 1.1,
    "suppressed": false,
    "total": 4631
  },
  "sort": "reviewDate desc, id desc",
  "source_url": "https://www.bbb.org/us/wa/seattle/profile/ecommerce/amazoncom-1296-7039385/customer-reviews?page=1",
  "total_found": 4631,
  "total_pages": 464
}
```

### Response fields

| Field | Meaning |
|---|---|
| `reviews[].id` | Unique identifier string assigned to the review. |
| `reviews[].star_rating` | Numeric rating given by the reviewer, expressed as an integer from 1 to 5. |
| `reviews[].display_name` | Public name or formatted initials of the customer who posted the review. |
| `reviews[].date` | Submission date of the review in YYYY-MM-DD format. |
| `reviews[].text` | Full text content of the customer review. |
| `reviews_summary.average_star_rating` | Overall average star rating calculated across all customer reviews. |
| `reviews_summary.total` | Total count of customer reviews associated with the business profile. |
| `has_more` | Boolean indicator showing if additional pages of reviews are available. |
| `total_pages` | Total number of review pages available. |

### Notes

- Provide either a complete BBB profile `url` or pair the 4-digit `bbb_id` with `business_id`, which can be retrieved using [bbb/search](/apis/bbb/search).
- Pagination is handled via the `page` parameter from 1 to 100, returning 10 reviews per page ordered by newest first.
- To retrieve formal customer disputes rather than star-rated reviews, use [bbb/complaints](/apis/bbb/complaints).
- Data comes from BBB and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bbb/reviews.json`](../../../catalog/models/bbb/reviews.json) · Store page: https://www.sandbase.ai/model/bbb/reviews
