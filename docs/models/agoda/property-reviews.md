# Agoda Property Reviews API: pricing, parameters and code examples

`agoda/property-reviews` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Review text and score breakdown for a known property id; Agoda-only counts with provider_id 332.

## Pricing

- **$0.01 per call** (USD)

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

Guest reviews of one property from Agoda's HotelReviews: per-provider counts (332 = Agoda's verified guests, 3038 = Booking.com, ...), the overall score with sub-scores and city averages, and a page of review cards (rating, title, text, stay month, traveller group, room type, hotel response). Agoda returns `page_size` reviews per provider interleaved; `provider_id` keeps one provider only (332 for Agoda-only).

### When to use

Review text and score breakdown for a known property id; Agoda-only counts with provider_id 332.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "combined_score": null,
  "count": 5,
  "name": "Vinpearl Landmark 81, Autograph Collection",
  "next_page": 2,
  "observed_at_ms": 1792518176797,
  "page": 1,
  "page_size": 5,
  "property_id": 6428322,
  "provider_id": 332,
  "providers": [
    {
      "is_default": true,
      "name": "Agoda",
      "provider_id": 332,
      "review_count": 514
    }
  ],
  "review_page_url": "https://www.agoda.com/vinpearl-landmark-81-autograph-collection/reviews/ho-chi-minh-city-vn.html",
  "reviews": [
    {
      "check_in_date": "2026-09-11T00:00:00+07:00",
      "helpful_votes": 0,
      "length_of_stay": 3,
      "negatives": null,
      "positives": null,
      "provider_id": 332,
      "provider_name": "Agoda",
      "rating": 10,
      "rating_text": "Exceptional",
      "response": {
        "date": "2026-09-28T10:14:06.648+07:00",
        "responder": "Vinpearl Landmark 81, Autograph Collection",
        "text": "Dear Guest,\nThank you for your wonderful review and for choosing Vinpearl Landmark 81, Autograph Collection.\n\nWe are truly honored to hear that, among the ma..."
      },
      "review_date": "2026-09-15T03:07:21+07:00",
      "review_id": 1180094955,
      "reviewer_country": "Australia",
      "reviewer_group": "Family with teens",
      "room_type": "Premier room, Sky view, Guest room, 2 Twin",
      "text": "I've stayed at many different 5 star hotels in Ho Chi  Minh City, this has to be the best that I've experienced. The service is amazing, and is the highlight...",
      "title": "Exceptional",
      "translated_from": "en"
    }
  ],
  "score": {
    "grades": [
      {
        "city_average": 8.4,
        "id": "cleanliness",
        "name": "Cleanliness",
        "score": 9.5
      }
    ],
    "max_score": 10,
    "provider_id": 332,
    "review_count": 1915,
    "score": 8.9,
    "text": "Excellent"
  },
  "sort": "most_recent",
  "source_url": "https://www.agoda.com/search?hotel=6428322&selectedproperty=6428322&tab=reviews"
}
```

### Notes

- Data comes from Agoda through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/property-reviews.json`](../../../catalog/models/agoda/property-reviews.json) · Store page: https://www.sandbase.ai/model/agoda/property-reviews
