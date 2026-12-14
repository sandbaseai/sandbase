# CarGurus Get Listing API: pricing, parameters and code examples

`cargurus/get-listing` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_listings, to read the full record of one vehicle.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/get-listing"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/get-listing', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/get-listing", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/get-listing", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/cargurus/get-listing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A CarGurus listing URL, https://www.cargurus.com/details/{listing_id}[?...]. Give exactly one of listing_id, url or first_result_of.  |
| `listing_id` | number |  | CarGurus inventory listing id (listings[].listing_id from search_listings). Give exactly one of listing_id, url or first_result_of.  |
| `first_result_of` | object |  | Read the first organic (non-sponsored) listing of a search_listings query (page 1, 50-mile radius, best match) instead of naming one; for when any current listing of a vehicle near a ZIP will do. Give exactly one of…  |

## Details

The CarGurus Get Listing API retrieves complete details for a single vehicle listing, including pricing, specifications, dealer contact information, and options. Requests require exactly one lookup parameter: a numeric listing ID, a direct listing URL, or a search query object targeting the first organic match.

### Use cases

- Retrieve comprehensive vehicle specifications and pricing after finding inventory via [cargurus/search-listings](/apis/cargurus/search-listings).
- Extract dealer contact information, physical location, and operating hours for a specific inventory listing.
- Check mandatory dealer fees, pricing breakdowns, and CarGurus deal ratings for price comparison workflows.
- Parse vehicle identification numbers (VINs) and equipment options from pasted CarGurus listing URLs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/get-listing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing_id": 465979252}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `first_result_of` | object | No | Read the first organic (non-sponsored) listing of a search_listings query (page 1, 50-mile radius, best match) instead of naming one; for when any current listing of a vehicle near a ZIP will do. Give exactly one of listing_id, url or first_result_of. |
| `listing_id` | number | No | CarGurus inventory listing id (listings[].listing_id from search_listings). Give exactly one of listing_id, url or first_result_of. |
| `url` | string | No | A CarGurus listing URL, https://www.cargurus.com/details/{listing_id}[?...]. Give exactly one of listing_id, url or first_result_of. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "base_price": 36886,
  "body_style": "sedan",
  "body_type_group_id": "bg6",
  "cargo_volume": "15 cu ft",
  "condition": "NEW",
  "country": "US",
  "currency": "USD",
  "deal_rating": "NA",
  "deal_score": null,
  "dealer_fees": [
    {
      "amount": 595,
      "name": "Documentation Fee",
      "type": "PrimaryDealerFee"
    }
  ],
  "description": "This 2027 Toyota Camry SE represents modern sedan excellence with striking blue exterior styling and comfortable boulder interior appointments. The efficient...",
  "doors": "4 doors",
  "drivetrain": "Front-Wheel Drive",
  "engine": "2.5L I4 Hybrid",
  "entity_id": "t121713",
  "expected_price": null,
  "exterior_color": "Reservoir Blue",
  "fuel_economy": {
    "city": null,
    "combined": null,
    "highway": null,
    "unit": null
  },
  "fuel_tank_capacity_gallons": 13,
  "fuel_type": "Hybrid",
  "listing_history": {
    "days_at_dealer": 10,
    "days_on_cargurus": 10
  },
  "listing_id": 465979252,
  "make": "Toyota",
  "make_id": "m7",
  "mileage": 0,
  "model": "Camry",
  "model_id": "d292",
  "observed_at_ms": 1797262412392,
  "options": [
    "Alloy Wheels"
  ],
  "pictures": [
    "https://static.cargurus.com/images/forsale/2026/12/04/09/00/2027_toyota_camry-pic-5631262218188051363-1024x768.jpeg"
  ],
  "postal_code": "03062",
  "price": 37481,
  "price_differential": null,
  "price_plus_fees": 37481,
  "safety_ratings": {
    "front_crash": null,
    "overall": null,
    "rollover": null,
    "side_crash": null
  },
  "saved_count": 0,
  "seller": {
    "average_rating": 4.333333333333333,
    "city": "Nashua",
    "country": "US",
    "hours": [
      {
        "close": "5:00 PM",
        "day": "Sun",
        "open": "11:00 AM"
      }
    ],
    "inventory_url": "https://www.cargurus.com/Cars/m-Toyota-of-Nashua-sp327343",
    "is_franchise_dealer": true,
    "latitude": 42.7295,
    "longitude": -71.4462,
    "name": "Toyota of Nashua",
    "phone": "+1 877-372-3043",
    "postal_code": "03062",
    "region": "NH",
    "review_count": 21,
    "seller_type": "DEALER",
    "service_provider_id": 327343,
    "street": "10 Marmon Drive",
    "website": "https://www.toyotaofnashua.com/?utm_source=cargurus.com&utm_medium=referral&utm_campaign=cargurus_listings",
    "website_domain": "www.toyotaofnashua.com"
  },
  "specifications": [
    {
      "category": "Overview",
      "items": [
        {
          "key": "make",
          "label": "Make",
          "value": "Toyota"
        }
      ]
    }
  ],
  "status": "OPEN",
  "stock_number": "N29848",
  "title": "2027 Toyota Camry SE FWD",
  "transmission": "Continuously Variable Transmission",
  "trim": "SE FWD",
  "url": "https://www.cargurus.com/details/465979252",
  "vehicle_history": null,
  "vin": "4T1DAACK5VU397248",
  "year": 2027
}
```

### Response fields

| Field | Meaning |
|---|---|
| `listing_id` | The unique numeric identifier for the CarGurus vehicle listing. |
| `vin` | The standard 17-character vehicle identification number. |
| `price` | The current asking price for the vehicle in whole USD. |
| `dealer_fees[].amount` | The monetary amount of an itemized dealer fee in USD. |
| `mileage` | The recorded odometer reading of the vehicle in miles. |
| `seller.service_provider_id` | The unique integer ID assigned to the dealership on CarGurus. |
| `seller.hours[].open` | The dealer opening time for a specific day formatted as standard 12-hour local time. |
| `specifications[].items[].value` | The textual description or metric value for a specific mechanical or trim specification. |
| `pictures[]` | Direct URLs pointing to high-resolution vehicle photographs hosted on CarGurus. |

### Notes

- Requests must include exactly one of 'listing_id', 'url', or 'first_result_of'; combining multiple targeting parameters will result in an error.
- Listings that have been removed, sold, or expired return a 'not_found' error status.
- To discover listing IDs across a target region before fetching full records, query [cargurus/search-listings](/apis/cargurus/search-listings).
- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/get-listing.json`](../../../catalog/models/cargurus/get-listing.json) · Store page: https://www.sandbase.ai/model/cargurus/get-listing
