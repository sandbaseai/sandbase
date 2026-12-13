# Agoda Property Rooms API: pricing, parameters and code examples

`agoda/property-rooms` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Exact-date, room-type-level, tax-inclusive totals with cancellation terms for a known property id.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/property-rooms", "property_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('agoda/property-rooms', {'property_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("agoda/property-rooms", {
  "property_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "agoda/property-rooms", sandbase.Params{
	"property_id": 10,
})
```

Same call via the path form: `POST /v1/api/agoda/property-rooms` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `rooms` | number |  | Rooms.  |
| `adults` | number |  | Adults.  |
| `nights` | number |  | Nights.  |
| `check_in` | string |  | Check-in date YYYY-MM-DD, today or later. Default: 30 days from today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |
| `children` | number |  | Children.  |
| `currency` | string |  | Pattern: ^[A-Za-z]{3}$.  |
| `property_id` | number | yes | Agoda property id (hotel id) from `suggest` or `search`.  |

## Details

The dated room grid of one property from Agoda's GetSecondaryData: property identity and address, and every room type with its offers: per-night price excluding and including taxes and fees, the whole-stay total excluding and including taxes and fees, the tax and fee lines (e.g. 'Service charge 5%', 'Tax 8%'), cancellation title, policy text and deadline code, breakfast, book-on-request and rooms left, in the requested currency.

### When to use

Exact-date, room-type-level, tax-inclusive totals with cancellation terms for a known property id.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/agoda/property-rooms" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"property_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `adults` | number | No | Adults. |
| `check_in` | string | No | Check-in date YYYY-MM-DD, today or later. Default: 30 days from today. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |
| `children` | number | No | Children. |
| `currency` | string | No | Pattern: ^[A-Za-z]{3}$. |
| `nights` | number | No | Nights. |
| `property_id` | number | Yes | Agoda property id (hotel id) from `suggest` or `search`. |
| `rooms` | number | No | Rooms. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accommodation_type": "Entire House",
  "address": {
    "area": "Bình Thạnh",
    "city": "Ho Chi Minh City",
    "city_id": 13170,
    "country": "Vietnam",
    "country_id": 38,
    "full": "Bình Thạnh, Ho Chi Minh City, Vietnam",
    "postal_code": null,
    "street": "720A Điện Biên Phủ, Khu phố 5, Thạnh Mỹ Tây, Hồ Chí Minh, Việt Nam"
  },
  "adults": 2,
  "check_in": "2026-11-19",
  "check_out": "2026-11-21",
  "child_policies": [
    {
      "description": "Stay for free if using existing bedding. Note, if you need a cot, it may incur an extra charge and is subject to availability.",
      "is_infant": true,
      "policy": "Infant 0-2 year(s)"
    }
  ],
  "children": 0,
  "currency": "USD",
  "english_name": "Landmark Plus 1BR - w/ Bathtub",
  "is_data_ready": true,
  "is_nha": true,
  "latitude": 10.79514915563495,
  "longitude": 106.72241646964196,
  "name": "Landmark Plus 1BR - w/ Bathtub",
  "nights": 2,
  "observed_at_ms": 1792518170815,
  "offer_count": 1,
  "property_id": 96461587,
  "room_type_count": 1,
  "room_types": [
    {
      "amenities": [
        "Air conditioning"
      ],
      "bed_summary": "1 queen bed",
      "cheapest_price": 30.57,
      "image_url": "https://pix8.agoda.net/hotelImages/96461587/0/5cdf898d21f0979fd42164229a9b6267.jpg?ce=3&s=208x117&ar=16x9",
      "is_dormitory": false,
      "max_extra_beds": 0,
      "max_occupancy": 2,
      "name": "home",
      "number_of_beds": "1 bed",
      "offers": [
        {
          "benefits": [
            "Free WiFi"
          ],
          "book_on_request": true,
          "booking_key": "1599678667|False|False|False|2|30.57",
          "breakfast_included": false,
          "cancellation_code": "5D100P_100P",
          "cancellation_description": "Stay flexible! Cancel for free before November 14, 2026 Any cancellation received within 5 days prior to the arrival date will be charged for the entire stay...",
          "cancellation_title": "Cancel for free before November 14, 2026",
          "currency": "USD",
          "free_cancellation": true,
          "max_occupancy": 2,
          "name": "home",
          "occupancy": 2,
          "offer_uid": "981efa0b-529e-2191-7e68-70994ae3e637",
          "per_night_exclusive": 30.57,
          "per_night_inclusive": 33.02,
          "rate_plan_id": 24412185,
          "rooms_left": 1,
          "supplier_id": 332,
          "supplier_name": "Agoda.com",
          "taxes_and_fees": 4.9,
          "taxes_and_surcharges": [
            "Service charge 5%"
          ],
          "total_exclusive": 61.14,
          "total_inclusive": 66.04,
          "total_pay_at_property": null,
          "urgency_message": "Our last room!"
        }
      ],
      "room_type_id": 1599678667
    }
  ],
  "rooms": 1,
  "source_url": "https://www.agoda.com/search?hotel=96461587&selectedproperty=96461587&checkIn=2026-11-19&los=2&rooms=1&adults=2&children=0&currency=USD",
  "star_rating": 1.5,
  "taxes_and_surcharges": "Service charge 5%, Tax 8%"
}
```

### Notes

- Data comes from Agoda through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/property-rooms.json`](../../../catalog/models/agoda/property-rooms.json) · Store page: https://www.sandbase.ai/model/agoda/property-rooms
