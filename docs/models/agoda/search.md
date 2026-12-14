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

Dated property listing near a landmark (`landmark_id`) or in a city (`city_id`) through Agoda's GraphQL landmarkSearch / citySearch: name, stars, type, page URL, address, coordinates, overall and Agoda-only review score and count, availability, cancellation type and free-cancellation deadline, and the cheapest offer's per-night and whole-stay price both excluding and including taxes and fees, in the requested currency. Paginated by `page`.

### When to use

Compare properties for exact dates and guests; get property ids for the detail functions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "adults": 2,
  "check_in": "2026-11-19",
  "check_out": "2026-11-21",
  "children": 0,
  "city_id": 13170,
  "city_name": "Ho Chi Minh City",
  "count": 11,
  "currency": "USD",
  "is_complete": true,
  "landmark_id": 1518284,
  "next_page": 2,
  "nights": 2,
  "observed_at_ms": 1792518164746,
  "page": 1,
  "page_size": 10,
  "properties": [
    {
      "accommodation_type_id": 29,
      "agoda_review_count": 658,
      "agoda_review_score": 7.5,
      "area": "Bình Thạnh",
      "area_id": 61314,
      "bathrooms": 1,
      "bedrooms": null,
      "beds": 1,
      "cancellation_type": "FreeCancellation",
      "city": "Ho Chi Minh City",
      "city_id": 13170,
      "country": "Vietnam",
      "country_code": "VN",
      "default_name": "Landmark 81 & Vinhomes - ZEN Saigon Citypoint",
      "free_cancellation_until": "2026-11-17T00:00:00.000+07:00",
      "image_url": "https://pix8.agoda.net/hotelImages/66755965/0/e637908a96ebf4117bb7e0022bf89318.jpeg?ce=3",
      "is_available": true,
      "is_ready": true,
      "is_sponsored": false,
      "latitude": 10.795099258422852,
      "longitude": 106.72203063964844,
      "name": "Landmark 81 & Vinhomes - ZEN Saigon Citypoint",
      "nearest_landmark": {
        "distance_m": 2924.76,
        "name": "Saigon Opera House (Ho Chi Minh Municipal Theater)"
      },
      "pay_at_hotel": false,
      "pay_later": true,
      "price": {
        "currency": "USD",
        "per_night_exclusive": 50.44,
        "per_night_exclusive_original": 50.44,
        "per_night_inclusive": 54.48,
        "per_night_inclusive_original": 54.48,
        "total_exclusive": 100.88,
        "total_inclusive": 108.96,
        "total_inclusive_crossed_out": null
      },
      "property_id": 66755965,
      "property_type": "NonHotel",
      "result_type": "NormalProperty",
      "review_count": 658,
      "review_score": 7.5,
      "room_size_sqm": 59,
      "rooms_left": 1,
      "star_rating": 5,
      "supplier_id": 332,
      "url": "https://www.agoda.com/celavie-serviced-apartment-the-landmark-81/hotel/ho-chi-minh-city-vn.html"
    }
  ],
  "rooms": 1,
  "scope": "landmark",
  "scope_name": "Landmark 81 SkyView",
  "sort": "recommended",
  "source_url": "https://www.agoda.com/search?poi=1518284&city=13170&checkIn=2026-11-19&los=2&rooms=1&adults=2&children=0&currency=USD",
  "total_properties": 395
}
```

### Notes

- Data comes from Agoda and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/search.json`](../../../catalog/models/agoda/search.json) · Store page: https://www.sandbase.ai/model/agoda/search
