# NYC Open Data Property Records Parcel Details API: pricing, parameters and code examples

`data-cityofnewyork-us/property-records-property` · data API · NYC Open Data · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/nyc-open-data.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=data-cityofnewyork-us%2Fproperty-records-property#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Owner of record, lot and building facts, assessed value or zoning for a parcel once you have its BBL (from `resolve_address`).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=data-cityofnewyork-us%2Fproperty-records-property#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=data-cityofnewyork-us%2Fproperty-records-property#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-cityofnewyork-us/property-records-property", "bbl": "1-835-41"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('data-cityofnewyork-us/property-records-property', {'bbl': '1-835-41'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("data-cityofnewyork-us/property-records-property", {
  "bbl": "1-835-41"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "data-cityofnewyork-us/property-records-property", sandbase.Params{
		"bbl": "1-835-41",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/data-cityofnewyork-us/property-records-property` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bbl` | string | yes | Borough-Block-Lot: the 10-digit form `1008350041` (borough 1-5, 5-digit block, 4-digit lot) or `1-835-41` / `1/835/41`.  |

## Details

This API retrieves tax-lot and property characteristics for a single New York City parcel using its Borough-Block-Lot (BBL) identifier. It returns ownership information, assessed values, lot and building square footage, zoning classifications, and geographical coordinates. It also provides the full raw MapPLUTO dataset row and a direct link to ACRIS records for the lot.

### Use cases

- Verify the recorded owner of record and property address for a specific tax lot.
- Look up assessed land and total tax values alongside total square footage for property appraisals.
- Check zoning districts, landmark status, and building class codes for zoning and land use analysis.
- Obtain building metrics such as floor count, unit counts, and construction or alteration years.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/data-cityofnewyork-us/property-records-property" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bbl": "1008350041"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bbl` | string | Yes | Borough-Block-Lot: the 10-digit form `1008350041` (borough 1-5, 5-digit block, 4-digit lot) or `1-835-41` / `1/835/41`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "acris_url": "https://a836-acris.nyc.gov/DS/DocumentSearch/BBL?borough=1&block=835&lot=41",
  "address": "338 5 AVENUE",
  "assessed_land_usd": 99000000,
  "assessed_total_usd": 577440900,
  "bbl": "1008350041",
  "block": 835,
  "borough": "MN",
  "borough_code": 1,
  "building_area_sqft": 2812739,
  "building_class": "O4",
  "commercial_area_sqft": 2812739,
  "community_district": "105",
  "council_district": "4",
  "data_last_modified": "Mon, 23 Nov 2026 20:31:37 GMT",
  "exempt_total_usd": 0,
  "land_use": "5",
  "landmark": "INDIVIDUAL AND INTERIOR LANDMARK",
  "latitude": 40.7484514,
  "longitude": -73.9857117,
  "lot": 41,
  "lot_area_sqft": 91351,
  "num_buildings": 1,
  "num_floors": 102,
  "observed_at_ms": 1798441467182,
  "office_area_sqft": 2685483,
  "owner_name": "ESRT EMPIRE STATE BUILDING, L.L.C.",
  "owner_type": "P",
  "pluto": {
    "address": "338 5 AVENUE",
    "affresfar": "12.00000000000",
    "areasource": "2",
    "assessland": "99000000.00000",
    "assesstot": "577440900.00000",
    "bbl": "1008350041.00000000",
    "bct2020": "1007600",
    "bctcb2020": "10076001003",
    "bldgarea": "2812739",
    "bldgclass": "O4",
    "bldgdepth": "425.0000000",
    "bldgfront": "198.0000000",
    "block": "835",
    "borocode": "1",
    "borough": "MN",
    "bsmtcode": "2",
    "builtfar": "30.79000000000",
    "cb2010": "1004",
    "cd": "105",
    "comarea": "2812739",
    "commfar": "15.00000000000",
    "council": "4",
    "ct2010": "76",
    "easements": "0",
    "exempttot": "0.00000",
    "ext": "N",
    "facilfar": "15.00000000000",
    "factryarea": "0",
    "firecomp": "L024",
    "garagearea": "0",
    "healtharea": "5200",
    "healthcenterdistrict": "15",
    "irrlotcode": true,
    "landmark": "INDIVIDUAL AND INTERIOR LANDMARK",
    "landuse": "5",
    "latitude": "40.7484514",
    "longitude": "-73.9857117",
    "lot": "41",
    "lotarea": "91351",
    "lotdepth": "500.0000000"
  },
  "pluto_version": "26v3",
  "residential_area_sqft": 0,
  "retail_area_sqft": 127256,
  "source_url": "https://data.cityofnewyork.us/resource/64uk-42ks.json?bbl=1008350041",
  "special_district_1": "MiD",
  "units_residential": 0,
  "units_total": 513,
  "year_altered_1": 2011,
  "year_altered_2": 0,
  "year_built": 1931,
  "zip_code": "10001",
  "zoning_district_1": "C5-3"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `bbl` | The 10-digit Borough-Block-Lot identifier for the property. |
| `owner_name` | The primary name of the property owner of record. |
| `assessed_total_usd` | The total assessed property value determined by the Department of Finance, in USD. |
| `building_area_sqft` | Total gross building floor area in square feet. |
| `building_class` | The Department of Finance building classification code indicating property use. |
| `zoning_district_1` | The primary zoning district code regulating the tax lot. |
| `num_floors` | The total number of floors in the primary building. |
| `acris_url` | A direct URL to search ACRIS property documents filtered to this lot's borough, block, and lot. |
| `pluto` | An object containing the full set of original MapPLUTO columns stored as string values. |

### Notes

- Accepts the BBL parameter as a 10-digit string (e.g., `1008350041`) or hyphen/slash-separated format (e.g., `1-835-41` or `1/835/41`).
- If you only have a street address, find the parcel's BBL first using [data-cityofnewyork-us/property-records-resolve-address](property-records-resolve-address.md).
- Returns `invalid_input` for malformed BBL formats and `not_found` when querying retired or non-existent BBLs.
- Data comes from NYC Open Data and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/data-cityofnewyork-us/property-records-property.json`](../../../catalog/models/data-cityofnewyork-us/property-records-property.json) · Store page: https://www.sandbase.ai/model/data-cityofnewyork-us/property-records-property
