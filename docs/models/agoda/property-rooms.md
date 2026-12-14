# Agoda Property Rooms API: pricing, parameters and code examples

`agoda/property-rooms` · data API · Agoda · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Exact-date, room-type-level, tax-inclusive totals with cancellation terms for a known property id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Agoda Property Rooms API returns room types, live rates, and booking offers for a specific accommodation over a chosen date range. It requires a target `property_id` alongside stay details including `check_in` date, duration in `nights`, occupancy counts, and preferred currency.

### Use cases

- Displaying available room tiers and bedding options for a specific hotel checkout flow.
- Comparing tax-inclusive totals against pre-tax rates across multiple rate plans.
- Evaluating cancellation terms and deadlines across competing room rates.
- Checking breakfast inclusion and real-time room inventory availability before reservation.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "accommodation_type": "Hotel",
  "address": {
    "area": "Malaga City Center",
    "city": "Málaga",
    "city_id": 12521,
    "country": "Spain",
    "country_id": 167,
    "full": "Av. de la Aurora, 31, Distrito Centro, Malaga City Center, Málaga, Spain, 29002",
    "postal_code": "29002",
    "street": "Av. de la Aurora, 31, Distrito Centro"
  },
  "adults": 2,
  "check_in": "2027-01-12",
  "check_out": "2027-01-13",
  "child_policies": [],
  "children": 0,
  "currency": "USD",
  "english_name": "Hotel Málaga Alameda Centro, Affiliated by Melia",
  "is_data_ready": true,
  "is_nha": false,
  "latitude": 36.7160568237305,
  "longitude": -4.43283319473267,
  "name": "Hotel Málaga Alameda Centro, Affiliated by Melia",
  "nights": 1,
  "observed_at_ms": 1797150514906,
  "offer_count": 52,
  "property_id": 10,
  "room_type_count": 6,
  "room_types": [
    {
      "amenities": [
        "Air conditioning"
      ],
      "bed_summary": "1 queen bed",
      "cheapest_price": 132.36,
      "image_url": "https://q-xx.bstatic.com/xdata/images/hotel/max300/940365991.jpg?k=6cde26a3ef0520245088c3c23aafb37a3e32df90e14702dcb962d79a4b61b3b2&o=",
      "is_dormitory": false,
      "max_extra_beds": 0,
      "max_occupancy": 2,
      "name": "Standard Room",
      "number_of_beds": "1 bed",
      "offers": [
        {
          "benefits": [],
          "book_on_request": false,
          "booking_key": "351704775|True|False|False|2|132.36",
          "breakfast_included": false,
          "cancellation_code": "365D100P_100P",
          "cancellation_description": "This special offer includes an extra-low price, but cannot be amended or cancelled. In case of a no-show, the property will not refund the booking. If you're...",
          "cancellation_title": "Non-refundable (Low price!)",
          "currency": "USD",
          "free_cancellation": false,
          "max_occupancy": 2,
          "name": "Standard Room",
          "occupancy": 2,
          "offer_uid": "8b28f95b-4131-1b4d-2536-d211bd0e7cf1",
          "per_night_exclusive": 132.36,
          "per_night_inclusive": 145.6,
          "rate_plan_id": 1197547,
          "rooms_left": 21,
          "supplier_id": 332,
          "supplier_name": "Agoda.com",
          "taxes_and_fees": 13.24,
          "taxes_and_surcharges": [
            "Tax 10%"
          ],
          "total_exclusive": 132.36,
          "total_inclusive": 145.6,
          "total_pay_at_property": null,
          "urgency_message": "Limited availability"
        }
      ],
      "room_type_id": 351704775
    }
  ],
  "rooms": 1,
  "source_url": "https://www.agoda.com/search?hotel=10&selectedproperty=10&checkIn=2027-01-12&los=1&rooms=1&adults=2&children=0&currency=USD",
  "star_rating": 4,
  "taxes_and_surcharges": "Tax 10%"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `property_id` | The unique numerical identifier for the hotel or accommodation property. |
| `address.full` | The complete street address, district, city, and postal code of the property. |
| `room_types[].name` | The commercial name of the room tier, such as 'Standard Room' or 'STANDARD CITY VIEW'. |
| `room_types[].bed_summary` | A text description of the bed configuration provided in the room type. |
| `room_types[].offers[].per_night_exclusive` | The nightly room rate excluding taxes and surcharges, formatted as a decimal number in the requested currency. |
| `room_types[].offers[].total_inclusive` | The aggregate cost for the entire stay duration including all taxes and fees. |
| `room_types[].offers[].taxes_and_surcharges[]` | An array of strings listing individual tax rules and percentage fees applied to the rate. |
| `room_types[].offers[].rooms_left` | The integer count of remaining rooms available to book under that specific rate plan. |

### Notes

- `property_id` values can be retrieved using [agoda/search](/apis/agoda/search) or [agoda/suggest](/apis/agoda/suggest).
- `check_in` must follow the `YYYY-MM-DD` date format and be set to today or a future date; defaults to 30 days ahead if omitted.
- `currency` must be provided as a 3-letter ISO alphabetic code matching regex `^[A-Za-z]{3}$` (such as `USD`).
- Data comes from Agoda and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/property-rooms.json`](../../../catalog/models/agoda/property-rooms.json) · Store page: https://www.sandbase.ai/model/agoda/property-rooms
