# DataSF Building Permits Get Permit API: pricing, parameters and code examples

`data-sf/building-permits-get-permit` · data API · DataSF · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/datasf.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=data-sf%2Fbuilding-permits-get-permit#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

After search_permits, or when you have a San Francisco permit number, to read every published column of one permit and its contacts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=data-sf%2Fbuilding-permits-get-permit#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=data-sf%2Fbuilding-permits-get-permit#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "data-sf/building-permits-get-permit", "permit_number": "M1000007"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('data-sf/building-permits-get-permit', {'permit_number': 'M1000007'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("data-sf/building-permits-get-permit", {
  "permit_number": "M1000007"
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
	result, err := c.Run(ctx, "data-sf/building-permits-get-permit", sandbase.Params{
		"permit_number": "M1000007",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/data-sf/building-permits-get-permit` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `permit_number` | string | yes | DBI permit number from search_permits (202405142075, M1000007). Pattern: ^\s*[A-Za-z0-9-]+\s*$.  |

## Details

This API retrieves detailed record data for a single San Francisco building permit using its Department of Building Inspection (DBI) permit number. It returns normalized permit fields, associated contacts such as licensed contractors and architects, and the raw source row with all published DBI columns. The endpoint requires a single permit number string.

### Use cases

- Inspect the full filing history and status timestamps for a permit found via the search endpoint.
- Verify the assigned licensed contractor and their CSLB license number for a specific construction job.
- Extract parcel-level zoning and structure details, including existing and proposed occupancy, stories, and unit counts.
- Audit estimated versus revised project valuation costs on an issued alteration permit.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/data-sf/building-permits-get-permit" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"permit_number": "202405142075"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `permit_number` | string | Yes | DBI permit number from search_permits (202405142075, M1000007). Pattern: ^\s*[A-Za-z0-9-]+\s*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "address": "3865 19th St",
  "applied_date": "2024-05-14",
  "city": "San Francisco",
  "completed_date": null,
  "contractors": [
    {
      "company": "Stricklin Construciton",
      "license_number": "552877",
      "name": "Paul Stricklin",
      "phone": null,
      "role": "contractor"
    }
  ],
  "description": "remove and replace (e) roof membrane at garage, remove and replace (e) decking, stucco +reinstall railings as necessary to perform roof replacement.",
  "expires_date": null,
  "housing_units": 0,
  "issued_date": "2024-05-14",
  "latitude": 37.759365226,
  "license": {
    "attribution": "City and County of San Francisco, Department of Building Inspection: Building Permits (https://data.sf.gov/d/i98e-djp9) and Building Permits Contacts (https:...",
    "name": "Open Data Commons Public Domain Dedication and License",
    "url": "http://opendatacommons.org/licenses/pddl/1.0/"
  },
  "longitude": -122.429502584,
  "observed_at_ms": 1798473382377,
  "parcel_id": "3600/103",
  "permit_class": "2 family dwelling",
  "permit_number": "202405142075",
  "permit_type": "otc alterations permit",
  "raw": {
    "adu": "N",
    "application_submission_method": "in-house",
    "approved_date": "2024-05-14T10:13:26.000",
    "block": "3600",
    "data_as_of": "2026-12-19T01:05:01.000",
    "data_loaded_at": "2026-12-19T05:52:44.421",
    "description": "remove and replace (e) roof membrane at garage, remove and replace (e) decking, stucco +reinstall railings as necessary to perform roof replacement.",
    "estimated_cost": "20000.0",
    "existing_construction_type": "5",
    "existing_construction_type_description": "wood frame (5)",
    "existing_occupancy": "R-3",
    "existing_units": "2.0",
    "existing_use": "2 family dwelling",
    "filed_date": "2024-05-14T09:35:50.000",
    "issued_date": "2024-05-14T10:13:26.000",
    "last_permit_activity_date": "2024-05-14T10:11:27.000",
    "location": {
      "coordinates": [
        -122.429502584
      ],
      "type": "Point"
    },
    "lot": "103",
    "neighborhoods_analysis_boundaries": "Castro/Upper Market",
    "number_of_existing_stories": "4",
    "number_of_proposed_stories": "4",
    "permit_creation_date": "2024-05-14T00:00:00.000",
    "permit_number": "202405142075",
    "permit_type": "8",
    "permit_type_definition": "otc alterations permit",
    "plansets": "0",
    "point_source": "eas_address_point",
    "primary_address_flag": "Y",
    "proposed_construction_type": "5",
    "proposed_construction_type_description": "wood frame (5)",
    "proposed_occupancy": "R-3",
    "proposed_units": "2.0",
    "proposed_use": "2 family dwelling",
    "record_id": "1695165473050",
    "revised_cost": "20000.0",
    "status": "issued",
    "status_date": "2024-05-14T10:13:26.000",
    "street_name": "19th",
    "street_number": "3865",
    "street_suffix": "St"
  },
  "source_url": "https://data.sf.gov/resource/i98e-djp9.json?permit_number=202405142075",
  "square_feet": null,
  "state": "CA",
  "status": "issued",
  "valuation_usd": 20000,
  "work_class": null,
  "zip": "94114"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `permit_number` | The San Francisco Department of Building Inspection permit tracking number as a string. |
| `status` | The current processing status of the permit, such as 'issued' or 'filed'. |
| `valuation_usd` | The total project valuation in US dollars as a numeric integer. |
| `contractors[].license_number` | The California Contractors State License Board (CSLB) license number associated with the contact. |
| `contractors[].role` | The assigned project role for the contact, such as 'contractor', 'architect', or 'agent'. |
| `parcel_id` | The San Francisco assessor parcel identifier formatted as block/lot. |
| `raw.adu` | Single-character flag ('Y' or 'N') indicating whether the permit involves an accessory dwelling unit. |
| `raw.location.coordinates` | Geographic point expressed as an array of two floats: longitude followed by latitude. |
| `raw.supervisor_district` | The San Francisco Board of Supervisors municipal district number for the permit address. |

### Notes

- The permit_number parameter accepts alphanumeric strings with optional hyphens matching the pattern ^\s*[A-Za-z0-9-]+\s*$.
- If a permit number does not exist in the DBI records, the API returns a not_found error response.
- To look up valid permit numbers by address or date range before requesting single permit details, use [data-sf/building-permits-search-permits](building-permits-search-permits.md).
- Data comes from DataSF open data portal and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/data-sf/building-permits-get-permit.json`](../../../catalog/models/data-sf/building-permits-get-permit.json) · Store page: https://www.sandbase.ai/model/data-sf/building-permits-get-permit
