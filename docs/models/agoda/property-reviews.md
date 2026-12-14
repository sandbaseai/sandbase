# Agoda Property Reviews API: pricing, parameters and code examples

`agoda/property-reviews` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Review text and score breakdown for a known property id; Agoda-only counts with provider_id 332.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/property-reviews", "property_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('agoda/property-reviews', {'property_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("agoda/property-reviews", {
  "property_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "agoda/property-reviews", sandbase.Params{
	"property_id": 10,
})
```

Same call via the path form: `POST /v1/api/agoda/property-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `sort` | string |  | Sort.  |
| `page_size` | number |  | Reviews per provider per page.  |
| `property_id` | number | yes | Property id.  |
| `provider_id` | number |  | Keep reviews from this provider only (332 = Agoda). Omit for every provider Agoda returns.  |

## Details

This API retrieves guest reviews, ratings, and category sub-scores for a specific Agoda accommodation by property ID. It returns aggregate review counts across integrated review providers alongside paginated review cards containing titles, text, ratings, and traveler details. It requires a numerical property ID, with optional filtering by provider ID, page size, page number, and sort order.

### Use cases

- Displaying categorized guest review scores like cleanliness and location on property detail pages.
- Extracting recent guest feedback and positive/negative sentiment for hospitality competitor monitoring.
- Filtering reviews specifically left by verified Agoda travelers using provider ID 332.
- Analyzing guest demographics by correlating review ratings with reviewer country, group type, and room type.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/property-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"property_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page. |
| `page_size` | number | No | Reviews per provider per page. |
| `property_id` | number | Yes | Property id. |
| `provider_id` | number | No | Keep reviews from this provider only (332 = Agoda). Omit for every provider Agoda returns. |
| `sort` | string | No | Sort. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "combined_score": null,
  "count": 20,
  "name": "Hotel Málaga Alameda Centro, Affiliated by Melia",
  "next_page": 2,
  "observed_at_ms": 1797150515460,
  "page": 1,
  "page_size": 10,
  "property_id": 10,
  "provider_id": null,
  "providers": [
    {
      "is_default": true,
      "name": "Agoda",
      "provider_id": 332,
      "review_count": 54
    }
  ],
  "review_page_url": "https://www.agoda.com/malaga-alameda-centro-affiliated-by-melia/reviews/malaga-es.html",
  "reviews": [
    {
      "check_in_date": "2026-11-03T00:00:00+07:00",
      "helpful_votes": 0,
      "length_of_stay": 5,
      "negatives": null,
      "positives": null,
      "provider_id": 332,
      "provider_name": "Agoda",
      "rating": 9.6,
      "rating_text": "Exceptional",
      "response": null,
      "review_date": "2026-11-08T03:13:00+07:00",
      "review_id": 1204933803,
      "reviewer_country": "South Korea",
      "reviewer_group": "Solo traveler",
      "room_type": "Premium",
      "text": "When I looked at the hotel photos on Agoda, it was hard to get a sense of what made the hotel special, and I was worried about whether it would be any good. ...",
      "title": "It was convenient and comfortable.",
      "translated_from": "ko"
    }
  ],
  "score": {
    "grades": [
      {
        "city_average": null,
        "id": "cleanliness",
        "name": "Cleanliness",
        "score": 9.2
      }
    ],
    "max_score": 10,
    "provider_id": 332,
    "review_count": 168,
    "score": 8.7,
    "text": "Excellent"
  },
  "sort": "most_recent",
  "source_url": "https://www.agoda.com/search?hotel=10&selectedproperty=10&tab=reviews"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `providers[].provider_id` | Numerical identifier for the review source platform, such as 332 for Agoda or 3038 for Booking.com. |
| `providers[].review_count` | Total number of reviews available from that specific provider. |
| `score.score` | Overall rating score on a scale up to score.max_score (typically 10). |
| `score.grades[].name` | Name of the sub-score rating category, such as Cleanliness, Facilities, or Location. |
| `score.grades[].score` | Numeric rating achieved for the specific sub-score category. |
| `reviews[].rating` | Individual review score given by the guest, represented as a floating-point number up to 10. |
| `reviews[].reviewer_group` | Category of traveler submitting the review, such as Solo traveler or Family with young children. |
| `reviews[].review_date` | Submission timestamp of the review in ISO 8601 format with timezone offset. |
| `reviews[].text` | Full text body of the review submitted by the guest, or null if split into separate positive and negative fields. |
| `next_page` | Page number to use in the subsequent request for pagination, or null if no further pages exist. |

### Notes

- When `provider_id` is omitted, the API interleaves reviews across all available sources, returning up to `page_size` items per provider.
- Pass `provider_id` set to `332` to restrict review results exclusively to Agoda-verified guests.
- Properties can be located using the [agoda/search](/apis/agoda/search) or [agoda/suggest](/apis/agoda/suggest) endpoints to obtain the required numerical `property_id`.
- Data comes from Agoda and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/property-reviews.json`](../../../catalog/models/agoda/property-reviews.json) · Store page: https://www.sandbase.ai/model/agoda/property-reviews
