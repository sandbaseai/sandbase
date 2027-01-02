# Los Angeles County Assessor Parcel Details API: pricing, parameters and code examples

`portal-assessor-lacounty/get-parcel` · data API · Los Angeles County Assessor · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/los-angeles-county-assessor.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=portal-assessor-lacounty%2Fget-parcel#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Look up classification, lot size / acreage, assessed values and building characteristics for a known AIN or APN.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=portal-assessor-lacounty%2Fget-parcel#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=portal-assessor-lacounty%2Fget-parcel#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "portal-assessor-lacounty/get-parcel", "ain": "https://portal.assessor.lacounty.gov/parceldetail/3061012028"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('portal-assessor-lacounty/get-parcel', {'ain': 'https://portal.assessor.lacounty.gov/parceldetail/3061012028'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("portal-assessor-lacounty/get-parcel", {
  "ain": "https://portal.assessor.lacounty.gov/parceldetail/3061012028"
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
	result, err := c.Run(ctx, "portal-assessor-lacounty/get-parcel", sandbase.Params{
		"ain": "https://portal.assessor.lacounty.gov/parceldetail/3061012028",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/portal-assessor-lacounty/get-parcel` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `ain` | string | yes | 10-digit AIN (`3061012028`), a 4-3-3 APN (`3061-012-028`), or a portal detail URL (`https://portal.assessor.lacounty.gov/parceldetail/3061012028`).  |

## Details

Returns detailed assessor records for a single Los Angeles County parcel using its Assessor Identification Number (AIN), Assessor Parcel Number (APN), or portal URL. The response includes situs address, property use codes, current and base roll valuations, lot dimensions and zoning, tax status, and structural building sub-parts. It also provides links to official parcel map PDFs and local district office contacts.

### Use cases

- Retrieve current and base-year assessed land and improvement values for tax estimation.
- Verify lot dimensions, reported acreage, usable square footage, and zoning codes for land evaluation.
- Inspect residential or commercial building characteristics, including design type, square footage, year built, and depreciation metrics.
- Check parcel tax rate areas and delinquency status before processing property transactions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/portal-assessor-lacounty/get-parcel" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ain": "3061012028"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ain` | string | Yes | 10-digit AIN (`3061012028`), a 4-3-3 APN (`3061-012-028`), or a portal detail URL (`https://portal.assessor.lacounty.gov/parceldetail/3061012028`). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "ain": "3061012028",
  "apn": "3061-012-028",
  "base_value": {
    "improvement": 1000,
    "land": 158000,
    "year": "2006"
  },
  "create_date": null,
  "current_roll": {
    "base_year": "2026",
    "improvement_base_year": 2006,
    "improvement_reason_code": "T",
    "improvement_reason_detail": "Change in Ownership (Transfer)",
    "improvement_value": 1384,
    "land_base_year": 2006,
    "land_reason_code": "T",
    "land_reason_detail": "Change in Ownership (Transfer)",
    "land_value": 220230
  },
  "delete_date": null,
  "district_office": {
    "city": "Lancaster, CA",
    "cluster": "01018",
    "cluster_name": "JUNIPER HILLS",
    "division": "Lancaster Office",
    "hours": "M-F 8:00 am to 5:00 pm",
    "name": "Lancaster Office",
    "phone": "(661) 940-6700",
    "region": "A1",
    "street": "251 E. Avenue K 6",
    "toll_free": "1 (888) 807-2111",
    "zip": "93535"
  },
  "improvements_summary": {
    "bathrooms": 0,
    "bedrooms": 0,
    "design_type": "0100",
    "effective_year": "1920",
    "quality_class": "D1B",
    "sqft_main": 435,
    "sub_part_number": "0101",
    "units": 1,
    "year_built": "1910"
  },
  "land": {
    "acres_from_sqft": 39.5927,
    "acres_reported": "39",
    "depth": 0,
    "legal_description": "EX OF ST LOT 16 IN SEC   18 T   4N R  9W",
    "lot": {
      "code_split": "N",
      "corner": "N",
      "flight": "N",
      "freeway": "N",
      "golf": "N",
      "horse": "N",
      "impairment": "None",
      "sewer": "N",
      "traffic": "N",
      "view": "None"
    },
    "sqft_lot": 1724657,
    "usable_sqft_lot": 0,
    "width": 0,
    "zoning_pdb": "LCA12*"
  },
  "location": {
    "latitude": 34.42642845,
    "longitude": -117.86794992
  },
  "observed_at_ms": 1798473527122,
  "parcel_map_pdf_url": "https://maps.assessor.lacounty.gov/GeoCortex/Essentials/PAIS/REST/sites/PAIS/Resources/ParcelMap?f=file&MapId=3061-012-",
  "parcel_map_viewer_url": "https://maps.assessor.lacounty.gov/GeoCortex/Essentials/PAIS/REST/sites/PAIS/VirtualDirectory/AssessorMaps/ViewMap.html?val=3061-012",
  "parcel_status": "ACTIVE",
  "parcel_type": "Regular Fee Parcel",
  "pdb_effective_date": "12/11/2026",
  "portal_url": "https://portal.assessor.lacounty.gov/parceldetail/3061012028",
  "roll_preparation": {
    "base_year": "2027",
    "improvement_base_year": "0",
    "improvement_reason_code": "0",
    "improvement_value": 1411,
    "land_base_year": "0",
    "land_reason_code": "0",
    "land_value": 224634
  },
  "situs": {
    "city": "VALYERMO CA",
    "street": "CBN/DEVILS PUNCH BOWL/VIC 145STE",
    "zip": "93563-0000"
  },
  "source_url": "https://portal.assessor.lacounty.gov/api/parceldetail?ain=3061012028",
  "sub_parts": [
    {
      "added_depreciation_percent": 75,
      "added_depreciation_type": "16",
      "bathrooms": 0,
      "bedrooms": 0,
      "depreciation": "UL70",
      "depreciation_type": "Physical, Deferred Maintenance",
      "design_type": "0100",
      "design_type_descriptions": {
        "digit_1": "Residential",
        "digit_2": "Single Family Residence",
        "digit_3": "Unused or Unknown Code (No Meaning)",
        "digit_4": "Unused or Unknown Code (No Meaning)"
      },
      "effective_year": "1920",
      "quality_class": "D1B",
      "rcn_other": 880,
      "rcn_other_trended": 6673,
      "rcn_year_change": "1975",
      "sqft_main": 435,
      "sub_part_number": "0101",
      "units": 1,
      "year_built": "1910"
    }
  ],
  "tax": {
    "defaulted_year": null,
    "exemption": "None",
    "rate_area": "16784",
    "status": "CURRENT"
  },
  "trended_base_value": {
    "improvement": null,
    "land": null
  },
  "use_code": "0100",
  "use_code_descriptions": {
    "digit_1": "Residential",
    "digit_2": "Single Family Residence",
    "digit_3": "Open",
    "digit_4": "Unused or Unknown Code (No Meaning)"
  },
  "use_type": "Single Family Residence",
  "use_type_code": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `ain` | The 10-digit unhyphenated Assessor Identification Number identifying the parcel. |
| `situs` | The physical address of the property, including street, city, and ZIP code. |
| `current_roll.land_value` | Assessed market value of the land for the current tax roll year, in whole dollars. |
| `current_roll.improvement_value` | Assessed value of structural improvements on the parcel for the current tax roll year, in whole dollars. |
| `land.sqft_lot` | Total gross land area of the parcel in square feet. |
| `land.zoning_pdb` | Zoning classification code assigned to the parcel in the property database. |
| `sub_parts[].sqft_main` | Main structural square footage for an individual building sub-part. |
| `sub_parts[].year_built` | Four-digit construction year recorded for the building segment. |
| `parcel_map_pdf_url` | Direct URL to download the official assessor parcel map book page as a PDF. |
| `tax.status` | Current tax standing for the parcel, such as CURRENT or defaulted. |

### Notes

- Accepts a 10-digit AIN (e.g., `3061012028`), a hyphenated 4-3-3 APN (e.g., `3061-012-028`), or a complete portal parcel detail URL.
- Owner names are omitted across all records as they are not published by the portal.
- To find an AIN for an unknown address, query [portal-assessor-lacounty/search-parcels](search-parcels.md), or retrieve GIS boundaries via [portal-assessor-lacounty/get-parcel-geometry](get-parcel-geometry.md).
- Data comes from Los Angeles County Assessor Portal and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/portal-assessor-lacounty/get-parcel.json`](../../../catalog/models/portal-assessor-lacounty/get-parcel.json) · Store page: https://www.sandbase.ai/model/portal-assessor-lacounty/get-parcel
