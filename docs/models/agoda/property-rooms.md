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

### Notes

- Data comes from Agoda through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/agoda/property-rooms.json`](../../../catalog/models/agoda/property-rooms.json) · Store page: https://www.sandbase.ai/model/agoda/property-rooms
