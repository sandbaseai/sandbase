# CarGurus Search Listings API: pricing, parameters and code examples

`cargurus/search-listings` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Finding used vehicles for sale near a US ZIP code, comparing prices against CarGurus' market value, or enumerating trims and counts for a model in an area.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cargurus/search-listings", "zip": "02139"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cargurus/search-listings', {'zip': '02139'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cargurus/search-listings", {
  "zip": "02139"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cargurus/search-listings", sandbase.Params{
	"zip": "02139",
})
```

Same call via the path form: `POST /v1/api/cargurus/search-listings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `zip` | string | yes | 5-digit US ZIP code the search radius is centred on. A ZIP the site cannot resolve is invalid_input. Pattern: ^[0-9]{5}$.  |
| `page` | number |  | 1-based page number (page 1 carries 18 organic results, later pages 21, plus sponsored tiles); use next_page from the previous result. A page past the last one is invalid_input.  |
| `end_year` | number |  | Latest model year.  |
| `sort_dir` | string |  | Sort direction. Default ASC.  |
| `entity_id` | string |  | CarGurus ontology id to search: a make (m7 = Toyota), model (d292 = Toyota Camry), model year (c33246) or trim (t56819), from suggest_vehicles, list_makes or list_models. Omit to search all vehicles. Pattern:…  |
| `max_price` | number |  | Maximum listing price in USD.  |
| `min_price` | number |  | Minimum listing price in USD.  |
| `sort_type` | string |  | Sort key: BEST_MATCH (default), DEAL_SCORE (best deals first), PRICE, MILEAGE, PROXIMITY, NEWEST_CAR_YEAR, AGE_IN_DAYS (listing age).  |
| `start_year` | number |  | Earliest model year.  |
| `max_mileage` | number |  | Maximum odometer miles.  |
| `max_results` | number |  | Return only the first N listings of the page (the site's page is 24 tiles; next_page still advances by site page). Default: the whole page.  |
| `min_mileage` | number |  | Minimum odometer miles.  |
| `distance_miles` | number |  | Search radius in miles; the site offers 10, 25, 50, 75, 100, 150, 200, 500 and 50000 (nationwide). Default 50. Only listings physically within the radius are returned (the site's nationwide store-transfer /…  |
| `transmission_types` | array |  | Transmission filter.  |
| `body_type_group_ids` | array |  | Body style group ids: 0 Coupe, 1 Convertible, 3 Hatchback, 4 Minivan, 5 Pickup Truck, 6 Sedan, 7 SUV / Crossover, 8 Van, 9 Wagon (the numeric part of a listing's body_type_group_id bg<n>).  |
| `make_model_trim_paths` | array |  | Make/model/trim paths as the site encodes them, e.g. ["m7", "m7/d292"] or ["m7/d292/XLE AWD"] (a trims facet value). Usually unnecessary: the site derives them from entity_id.  |

## Details

Returns CarGurus used vehicle listings, aggregate facet counts, and resolved geolocation data within a radius of a US ZIP code. Searches require a five-digit US ZIP code and accept optional filters for ontology entity IDs, body style, price, model year, mileage, transmission, and sorting criteria. Each page contains up to 24 vehicle records, including pricing analysis, seller details, vehicle specifications, and deal ratings.

### Use cases

- Search for available used vehicles within a specific mileage radius of a local ZIP code.
- Compare actual listing prices against CarGurus' expected market valuations and deal scores.
- Enumerate regional inventory facet counts across body styles, conditions, and deal ratings.
- Monitor recent vehicle price drops and days on market for competitive inventory tracking.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cargurus/search-listings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"zip": "02139"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `body_type_group_ids` | array<number> | No | Body style group ids: 0 Coupe, 1 Convertible, 3 Hatchback, 4 Minivan, 5 Pickup Truck, 6 Sedan, 7 SUV / Crossover, 8 Van, 9 Wagon (the numeric part of a listing's body_type_group_id bg<n>). |
| `distance_miles` | number | No | Search radius in miles; the site offers 10, 25, 50, 75, 100, 150, 200, 500 and 50000 (nationwide). Default 50. Only listings physically within the radius are returned (the site's nationwide store-transfer / home-delivery padding is switched off). |
| `end_year` | number | No | Latest model year. |
| `entity_id` | string | No | CarGurus ontology id to search: a make (m7 = Toyota), model (d292 = Toyota Camry), model year (c33246) or trim (t56819), from suggest_vehicles, list_makes or list_models. Omit to search all vehicles. Pattern: ^[mdct][0-9]{1,9}$. |
| `make_model_trim_paths` | array<string> | No | Make/model/trim paths as the site encodes them, e.g. ["m7", "m7/d292"] or ["m7/d292/XLE AWD"] (a trims facet value). Usually unnecessary: the site derives them from entity_id. |
| `max_mileage` | number | No | Maximum odometer miles. |
| `max_price` | number | No | Maximum listing price in USD. |
| `max_results` | number | No | Return only the first N listings of the page (the site's page is 24 tiles; next_page still advances by site page). Default: the whole page. |
| `min_mileage` | number | No | Minimum odometer miles. |
| `min_price` | number | No | Minimum listing price in USD. |
| `page` | number | No | 1-based page number (page 1 carries 18 organic results, later pages 21, plus sponsored tiles); use next_page from the previous result. A page past the last one is invalid_input. |
| `sort_dir` | string | No | Sort direction. Default ASC. |
| `sort_type` | string | No | Sort key: BEST_MATCH (default), DEAL_SCORE (best deals first), PRICE, MILEAGE, PROXIMITY, NEWEST_CAR_YEAR, AGE_IN_DAYS (listing age). |
| `start_year` | number | No | Earliest model year. |
| `transmission_types` | array<string> | No | Transmission filter. |
| `zip` | string | Yes | 5-digit US ZIP code the search radius is centred on. A ZIP the site cannot resolve is invalid_input. Pattern: ^[0-9]{5}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 22,
  "country": "US",
  "currency": "USD",
  "facets": [
    {
      "filter_key": "bodyTypeGroupIds",
      "label": "Body style",
      "name": "BODY_TYPE_GROUP",
      "options": [
        {
          "count": 1092,
          "label": "Coupe",
          "name": "0",
          "value": 0
        }
      ]
    }
  ],
  "listings": [
    {
      "base_price": 7918,
      "body_type": "Sedan",
      "body_type_group_id": "bg6",
      "condition": null,
      "days_on_market": 107,
      "deal_rating": "GOOD_PRICE",
      "deal_score": 1.8882978,
      "distance_miles": 6.4019566,
      "doors": "4 doors",
      "drivetrain": "All-Wheel Drive",
      "engine": "248 hp 3.5L V6",
      "entity_id": "t74038",
      "expected_price": 8919,
      "exterior_color": "Black",
      "features": [
        "Sport Package"
      ],
      "fuel_type": "Gasoline",
      "interior_color": "Black",
      "is_cpo": false,
      "is_new": false,
      "listing_id": 457326789,
      "make": "Mercedes-Benz",
      "make_id": "m43",
      "mileage": 105185,
      "model": "C-Class",
      "model_id": "d66",
      "mpg_city": null,
      "mpg_combined": null,
      "mpg_highway": null,
      "picture_count": 36,
      "picture_url": "https://static.cargurus.com/images/forsale/2026/09/29/00/38/2013_mercedes-benz_c-class-pic-590518758828085131-1024x768.jpeg",
      "price": 7918,
      "price_differential": 389,
      "price_drop": {
        "current_price": 7918,
        "difference": 482,
        "last_drop_at_ms": 1797099462000,
        "original_price": 10995,
        "previous_price": 8400
      },
      "price_plus_fees": 8530,
      "safety_rating": "5",
      "seller": {
        "city": "Malden",
        "display_location": "Malden, MA",
        "name": "Prestige Motor Sales",
        "phone": "+1 781-488-5521",
        "postal_code": "02148",
        "region": "MA",
        "sales_status": "PAYING",
        "service_provider_id": 279960
      },
      "sponsored": true,
      "stock_number": "284371",
      "tile_type": "LISTING_USED_PRIORITY",
      "title": "2013 Mercedes-Benz C-Class",
      "transmission": "7-Speed Automatic",
      "trim": "C 300 Sport Sedan 4MATIC",
      "url": "https://www.cargurus.com/details/457326789",
      "vin": "WDDGF8AB1DR284371",
      "year": 2013
    }
  ],
  "location": {
    "latitude": 42.3644,
    "longitude": -71.1012,
    "name": "Cambridge, MA",
    "region": "MA"
  },
  "next_page": 2,
  "observed_at_ms": 1797150536062,
  "page_count": 2536,
  "page_listings": 22,
  "page_number": 1,
  "query": {
    "body_type_group_ids": [],
    "distance_miles": 50,
    "end_year": null,
    "entity_id": null,
    "make_model_trim_paths": [],
    "max_mileage": null,
    "max_price": null,
    "max_results": null,
    "min_mileage": null,
    "min_price": null,
    "page": 1,
    "sort_dir": "ASC",
    "sort_type": "BEST_MATCH",
    "start_year": null,
    "transmission_types": [],
    "zip": "02139"
  },
  "source_url": "https://www.cargurus.com/search?zip=02139&distance=50&isDeliveryEnabled=false&sortType=BEST_MATCH&sortDir=ASC",
  "total_listings": 53242
}
```

### Response fields

| Field | Meaning |
|---|---|
| `listings[].listing_id` | CarGurus unique integer identifier for the vehicle listing. |
| `listings[].vin` | 17-character standard vehicle identification number. |
| `listings[].price` | Listing purchase price in US dollars before additional dealership fees. |
| `listings[].expected_price` | CarGurus estimated baseline market value in US dollars for the vehicle. |
| `listings[].deal_rating` | Price assessment tier, such as GREAT_PRICE, GOOD_PRICE, or FAIR_PRICE. |
| `listings[].distance_miles` | Radial distance in miles from the queried ZIP code centroid to the vehicle location. |
| `listings[].days_on_market` | Number of days the vehicle has been actively listed on the marketplace. |
| `listings[].seller.name` | Business name of the dealership offering the vehicle for sale. |
| `facets[].options[].count` | Total matching inventory count available under a specific facet option. |
| `next_page` | 1-based integer index for retrieving the next page of search results, or null when on the final page. |

### Notes

- A valid 5-digit US ZIP code matching pattern `^[0-9]{5}$` is required; unresolvable ZIP codes return an invalid input error.
- Search pagination is 1-based, returning 18 organic results on page 1 and up to 21 organic results on subsequent pages alongside sponsored listings.
- Entity IDs for make, model, or trim filtering can be discovered using [cargurus/suggest-vehicles](/apis/cargurus/suggest-vehicles) or [cargurus/list-models](/apis/cargurus/list-models).
- Full details for any individual vehicle can be retrieved by passing `listings[].listing_id` to [cargurus/get-listing](/apis/cargurus/get-listing).
- Data comes from CarGurus and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/search-listings.json`](../../../catalog/models/cargurus/search-listings.json) · Store page: https://www.sandbase.ai/model/cargurus/search-listings
