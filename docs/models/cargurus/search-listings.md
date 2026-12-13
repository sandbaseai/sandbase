# CarGurus Search Listings API: pricing, parameters and code examples

`cargurus/search-listings` · data API · CarGurus · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Finding used vehicles for sale near a US ZIP code, comparing prices against CarGurus' market value, or enumerating trims and counts for a model in an area.

## Pricing

- **$0.01 per call** (USD)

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

Search CarGurus used-car listings within distance_miles of a US ZIP code. Narrow by ontology entity (make m<n>, model d<n>, trim t<n>) or make_model_trim_paths, price, model year, mileage, body style, transmission and sort order. Returns one page of up to 24 listings (18 on page 1) (id, VIN, title, year/make/model/trim, price in USD with CarGurus' expected price and deal rating, mileage, days on market, distance, colors, powertrain, photo, dealer summary), the total match count, the resolved search location, selected facets with counts (body style, condition, deal rating, transmission, fuel, drivetrain, seller type, color, trims) and the next page number. Sponsored tiles (priority, featured, highlight) are listings marked sponsored=true; a sponsored tile that repeats an organic row on the same page is dropped, as are merchandising cards. Only listings within distance_miles are returned (no nationwide delivery or store-transfer padding).

### When to use

Finding used vehicles for sale near a US ZIP code, comparing prices against CarGurus' market value, or enumerating trims and counts for a model in an area. Chain listing_id into get_listing, entity_id into model_owner_reviews, and use suggest_vehicles or list_makes/list_models to obtain entity ids first.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 8,
  "country": "US",
  "currency": "USD",
  "facets": [
    {
      "filter_key": "bodyTypeGroupIds",
      "label": "Body style",
      "name": "BODY_TYPE_GROUP",
      "options": [
        {
          "count": 664,
          "label": "Sedan",
          "name": "6",
          "value": 6
        }
      ]
    }
  ],
  "listings": [
    {
      "base_price": 23498,
      "body_type": "Sedan",
      "body_type_group_id": "bg6",
      "condition": null,
      "days_on_market": 23,
      "deal_rating": "GREAT_PRICE",
      "deal_score": 0.87492126,
      "distance_miles": 15.050436,
      "doors": "4 doors",
      "drivetrain": "All-Wheel Drive",
      "engine": "202 hp 2.5L I4",
      "entity_id": "t95568",
      "expected_price": 26205,
      "exterior_color": "Supersonic Red",
      "features": [
        "Sunroof/Moonroof"
      ],
      "fuel_type": "Gasoline",
      "interior_color": "Ash",
      "is_cpo": false,
      "is_new": false,
      "listing_id": 461691165,
      "make": "Toyota",
      "make_id": "m7",
      "mileage": 28635,
      "model": "Camry",
      "model_id": "d292",
      "mpg_city": 25,
      "mpg_combined": 29.05,
      "mpg_highway": 34,
      "picture_count": 23,
      "picture_url": "https://static.cargurus.com/images/forsale/2026/11/07/18/13/2021_toyota_camry-pic-1701030009584031714-1024x768.jpeg",
      "price": 23498,
      "price_differential": 2707,
      "price_drop": null,
      "price_plus_fees": 23997,
      "safety_rating": "5",
      "seller": {
        "city": "Sudbury",
        "display_location": "Sudbury, MA",
        "name": "Mercedes-Benz of Sudbury",
        "phone": "+1 000-000-0000",
        "postal_code": "01776",
        "region": "MA",
        "sales_status": "PAYING",
        "service_provider_id": 152311
      },
      "sponsored": true,
      "stock_number": "MU042144P",
      "tile_type": "LISTING_USED_FEATURED",
      "title": "2021 Toyota Camry",
      "transmission": "Automatic",
      "trim": "SE AWD",
      "url": "https://www.cargurus.com/details/461691165",
      "vin": "4T1G11BK9MU042144",
      "year": 2021
    }
  ],
  "location": {
    "latitude": 42.3644,
    "longitude": -71.1012,
    "name": "Cambridge, MA",
    "region": "MA"
  },
  "next_page": 2,
  "observed_at_ms": 1794096000000,
  "page_count": 32,
  "page_listings": 20,
  "page_number": 1,
  "query": {
    "body_type_group_ids": [],
    "distance_miles": 50,
    "end_year": null,
    "entity_id": "d292",
    "make_model_trim_paths": [
      "m7"
    ],
    "max_mileage": null,
    "max_price": null,
    "max_results": 8,
    "min_mileage": null,
    "min_price": null,
    "page": 1,
    "sort_dir": "ASC",
    "sort_type": "BEST_MATCH",
    "start_year": null,
    "transmission_types": [],
    "zip": "02139"
  },
  "source_url": "https://www.cargurus.com/search?zip=02139&distance=50&entityId=d292&isDeliveryEnabled=false&sortType=BEST_MATCH&sortDir=ASC",
  "total_listings": 664
}
```

### Notes

- Data comes from CarGurus through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cargurus/search-listings.json`](../../../catalog/models/cargurus/search-listings.json) · Store page: https://www.sandbase.ai/model/cargurus/search-listings
