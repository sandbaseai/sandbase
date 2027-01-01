# US Census Bureau Geocoder Batch Geocode API: pricing, parameters and code examples

`geocoding-geo-census/batch-geocode` · data API · US Census Bureau Geocoder · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/us-census-bureau-geocoder.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=geocoding-geo-census%2Fbatch-geocode#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Use to standardize, geocode or tract-code a list of addresses and flag the ones that do not match.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=geocoding-geo-census%2Fbatch-geocode#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=geocoding-geo-census%2Fbatch-geocode#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "geocoding-geo-census/batch-geocode", "addresses": [{"id": "1", "zip": "20500", "city": "Washington", "state": "DC", "street": "1600 Pennsylvania Ave NW"}]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('geocoding-geo-census/batch-geocode', {'addresses': [{'id': '1', 'zip': '20500', 'city': 'Washington', 'state': 'DC', 'street': '1600 Pennsylvania Ave NW'}]})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("geocoding-geo-census/batch-geocode", {
  "addresses": [
    {
      "id": "1",
      "zip": "20500",
      "city": "Washington",
      "state": "DC",
      "street": "1600 Pennsylvania Ave NW"
    }
  ]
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
	result, err := c.Run(ctx, "geocoding-geo-census/batch-geocode", sandbase.Params{
		"addresses": []any{map[string]any{
			"id": "1",
			"zip": "20500",
			"city": "Washington",
			"state": "DC",
			"street": "1600 Pennsylvania Ave NW",
		}},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/geocoding-geo-census/batch-geocode` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `vintage` | string |  | Geography release for the benchmark, such as Current_Current (the default for Public_AR_Current), ACS2025_Current, Census2020_Current, or Census2020_Census2020 and Census2010_Census2020 with Public_AR_Census2020.…  |
| `addresses` | array | yes | 1 to 1,000 addresses.  |
| `benchmark` | string |  | Address-range release: Public_AR_Current (default), Public_AR_ACS2026, Public_AR_LUCA or Public_AR_Census2020. An unknown name fails as invalid_input listing the valid ones. Pattern: ^[A-Za-z0-9_]{1,60}$.  |
| `geographies` | boolean |  | Also return state, county, tract and block codes for each match.  |

## Details

Match up to 1,000 US addresses in one call through the geocoder's batch service. Each row comes back in input order as match, no_match or tie, with whether the match was exact, the standardized address, interpolated coordinates, the TIGER line and side, and with geographies (the default) its state, county, tract and block codes and block GEOID, plus counts of matched, unmatched and tied rows.

### When to use

Use to standardize, geocode or tract-code a list of addresses and flag the ones that do not match. A tie means several address ranges matched equally; retry that row with geocode and a fuller address. Same limits as geocode: not USPS validation, no apartment or suite, no ZIP+4. Give each row a street plus zip, or city and state; ids default to row numbers and must be unique.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/geocoding-geo-census/batch-geocode" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"addresses": ["[]"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `addresses` | array<string> | Yes | 1 to 1,000 addresses. |
| `benchmark` | string | No | Address-range release: Public_AR_Current (default), Public_AR_ACS2026, Public_AR_LUCA or Public_AR_Census2020. An unknown name fails as invalid_input listing the valid ones. Pattern: ^[A-Za-z0-9_]{1,60}$. |
| `geographies` | boolean | No | Also return state, county, tract and block codes for each match. |
| `vintage` | string | No | Geography release for the benchmark, such as Current_Current (the default for Public_AR_Current), ACS2025_Current, Census2020_Current, or Census2020_Census2020 and Census2010_Census2020 with Public_AR_Census2020. Defaults to the benchmark's default vintage. An unknown name fails as invalid_input listing the valid ones. Pattern: ^[A-Za-z0-9_]{1,60}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "benchmark": "Public_AR_Current",
  "matched": 3,
  "no_match": 1,
  "observed_at_ms": 1795205419259,
  "results": [
    {
      "block": "1034",
      "block_geoid": "110019800001034",
      "county_fips": "001",
      "exact": true,
      "id": "1",
      "input_address": "1600 Pennsylvania Ave NW, Washington, DC, 20500",
      "latitude": 38.898702605246,
      "longitude": -77.035189204737,
      "matched_address": "1600 PENNSYLVANIA AVE NW, WASHINGTON, DC, 20500",
      "side": "L",
      "state_fips": "11",
      "status": "match",
      "tiger_line_id": "76225813",
      "tract": "980000"
    }
  ],
  "source_url": "https://geocoding.geo.census.gov/geocoder/geographies/addressbatch",
  "submitted": 5,
  "tie": 1,
  "vintage": "Current_Current"
}
```

### Notes

- Data comes from US Census Bureau Geocoder and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/geocoding-geo-census/batch-geocode.json`](../../../catalog/models/geocoding-geo-census/batch-geocode.json) · Store page: https://www.sandbase.ai/model/geocoding-geo-census/batch-geocode
