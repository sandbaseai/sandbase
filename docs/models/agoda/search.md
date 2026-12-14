# Agoda Search API: pricing, parameters and code examples

`agoda/search` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Compare properties for exact dates and guests; get property ids for the detail functions.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('agoda/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("agoda/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "agoda/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/agoda/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `sort` | string |  | Sort.  |
| `rooms` | number |  | Rooms.  |
| `adults` | number |  | Adults.  |
| `nights` | number |  | Nights.  |
| `city_id` | number |  | Agoda city id from `suggest` (kind city, or the city_id of any suggestion). With `landmark_id` it only scopes content; alone it searches the whole city.  |
| `check_in` | string |  | Check-in date YYYY-MM-DD, today or later. Default: 30 days from today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `children` | number |  | Children.  |
| `currency` | string |  | Pattern: ^[A-Za-z]{3}$.  |
| `page_size` | number |  | Agoda may add sponsored rows on top of the requested size.  |
| `child_ages` | array |  | One age per child; defaults to 8 for each child when omitted (Agoda's own default child age).  |
| `landmark_id` | number |  | Agoda landmark id from `suggest` (kind landmark). Either this or `city_id`.  |

## Details

Returns dated property listings for a city or landmark search on Agoda, including pricing, review scores, availability, and location data. It requires either a city identifier or a landmark identifier along with optional stay parameters like guest count, check-in date, and length of stay. Use this endpoint to compare accommodations and retrieve property IDs for downstream room or review lookups.

### Use cases

- Find available hotels within a city for specific travel dates and guest counts.
- Search accommodations located near a specific landmark or point of interest.
- Compare property prices both with and without taxes and fees across multiple listings.
- Extract property IDs to query detailed room options or guest reviews using related endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"city_id": 13170}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `adults` | number | No | Adults. |
| `check_in` | string | No | Check-in date YYYY-MM-DD, today or later. Default: 30 days from today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `child_ages` | array<number> | No | One age per child; defaults to 8 for each child when omitted (Agoda's own default child age). |
| `children` | number | No | Children. |
| `city_id` | number | No | Agoda city id from `suggest` (kind city, or the city_id of any suggestion). With `landmark_id` it only scopes content; alone it searches the whole city. |
| `currency` | string | No | Pattern: ^[A-Za-z]{3}$. |
| `landmark_id` | number | No | Agoda landmark id from `suggest` (kind landmark). Either this or `city_id`. |
| `nights` | number | No | Nights. |
| `page` | number | No | Page. |
| `page_size` | number | No | Agoda may add sponsored rows on top of the requested size. |
| `rooms` | number | No | Rooms. |
| `sort` | string | No | Sort. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "adults": 2,
  "check_in": "2027-01-13",
  "check_out": "2027-01-14",
  "children": 0,
  "city_id": 13170,
  "city_name": "Ho Chi Minh City",
  "count": 22,
  "currency": "USD",
  "is_complete": true,
  "landmark_id": null,
  "next_page": 2,
  "nights": 1,
  "observed_at_ms": 1797262349962,
  "page": 1,
  "page_size": 20,
  "properties": [
    {
      "accommodation_type_id": 34,
      "agoda_review_count": 7613,
      "agoda_review_score": 8.6,
      "area": "Tân Bình",
      "area_id": 481744,
      "bathrooms": null,
      "bedrooms": null,
      "beds": null,
      "cancellation_type": "FreeCancellation",
      "city": "Ho Chi Minh City",
      "city_id": 13170,
      "country": "Vietnam",
      "country_code": "VN",
      "default_name": "ibis Saigon Airport",
      "free_cancellation_until": "2027-01-11T00:00:00.000+07:00",
      "image_url": "https://q-xx.bstatic.com/xdata/images/hotel/max500/948646098.jpg?k=31811606d1c84edec2eb780fdc52aeb56f422cc157b5638a832e73f5cc4a8829&o=",
      "is_available": true,
      "is_ready": true,
      "is_sponsored": false,
      "latitude": 10.813243865966797,
      "longitude": 106.66567993164062,
      "name": "ibis Saigon Airport",
      "nearest_landmark": {
        "distance_m": 4761.96,
        "name": "War Remnants Museum"
      },
      "pay_at_hotel": false,
      "pay_later": true,
      "price": {
        "currency": "USD",
        "per_night_exclusive": 75.06,
        "per_night_exclusive_original": 75.06,
        "per_night_inclusive": 86.69,
        "per_night_inclusive_original": 86.69,
        "total_exclusive": 75.06,
        "total_inclusive": 86.69,
        "total_inclusive_crossed_out": null
      },
      "property_id": 1602693,
      "property_type": "Hotel",
      "result_type": "NormalProperty",
      "review_count": 13798,
      "review_score": 8.6,
      "room_size_sqm": null,
      "rooms_left": 255,
      "star_rating": 4,
      "supplier_id": 29004,
      "url": "https://www.agoda.com/ibis-saigon-airport_2/hotel/ho-chi-minh-city-vn.html"
    }
  ],
  "rooms": 1,
  "scope": "city",
  "scope_name": "Ho Chi Minh City",
  "sort": "recommended",
  "source_url": "https://www.agoda.com/search?city=13170&checkIn=2027-01-13&los=1&rooms=1&adults=2&children=0&currency=USD",
  "total_properties": 8015
}
```

### Response fields

| Field | Meaning |
|---|---|
| `properties[].property_id` | The unique numeric identifier for the property on Agoda. |
| `properties[].name` | The display name of the property. |
| `properties[].star_rating` | The hotel star rating as an integer, or null if unrated. |
| `properties[].review_score` | The overall aggregated guest review score on a 10-point scale. |
| `properties[].nearest_landmark.distance_m` | The direct distance from the property to the nearest identified landmark in meters. |
| `properties[].price.per_night_inclusive` | The lowest available nightly rate including all taxes and fees, denominated in the response currency. |
| `properties[].price.total_inclusive` | The total stay price for the cheapest offer including all taxes and fees. |
| `properties[].free_cancellation_until` | The ISO 8601 timestamp deadline indicating when free cancellation expires, if applicable. |
| `properties[].is_sponsored` | A boolean indicating whether the listing is a sponsored advertisement. |
| `total_properties` | The total number of properties matching the search criteria across all pages. |

### Notes

- Location IDs can be resolved by searching city and landmark names using the [agoda/suggest](/apis/agoda/suggest) API.
- Search results are paginated via `page` and `page_size`, though Agoda may append additional sponsored listings beyond the requested page size.
- Dates must follow the `YYYY-MM-DD` format and default to 30 days from the current date if `check_in` is omitted.
- Use retrieved `property_id` values to inspect room-level availability and rates via the [agoda/property-rooms](/apis/agoda/property-rooms) API.
- Data comes from Agoda and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/search.json`](../../../catalog/models/agoda/search.json) · Store page: https://www.sandbase.ai/model/agoda/search
