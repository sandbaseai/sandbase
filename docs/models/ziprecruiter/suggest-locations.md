# ZipRecruiter Suggest Locations API: pricing, parameters and code examples

`ziprecruiter/suggest-locations` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a place name to the "City, ST" form that search_jobs, company_jobs and salary take.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ziprecruiter/suggest-locations", "prefix": "Austin, T"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ziprecruiter/suggest-locations', {'prefix': 'Austin, T'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ziprecruiter/suggest-locations", {
  "prefix": "Austin, T"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ziprecruiter/suggest-locations", sandbase.Params{
	"prefix": "Austin, T",
})
```

Same call via the path form: `POST /v1/api/ziprecruiter/suggest-locations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `prefix` | string | yes | Prefix.  |

## Details

This API provides location autocomplete suggestions for places across the United States and Canada based on a text query. It takes a partial location prefix string and returns matching geographic records with their administrative divisions, coordinates, and population data.

### Use cases

- Power typeahead search fields that autocomplete city and state inputs as users type.
- Format and standardize location strings before querying [ziprecruiter/search-jobs](/apis/ziprecruiter/search-jobs).
- Resolve ambiguous place names to specific GeoNames IDs and administrative regions.
- Obtain latitude and longitude coordinates for map-based radius searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ziprecruiter/suggest-locations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"prefix": "Austin, T"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `prefix` | string | Yes | Prefix. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "locations": [
    {
      "admin1_code": "OK",
      "city": "Austin Township",
      "country_code": "US",
      "geoname_id": "4529637",
      "lat": 36.20282,
      "lng": -99.65873,
      "loc_id": "4529637",
      "loc_type": "admin3",
      "name": "Austin Township, OK USA",
      "population": 0,
      "postal_code": null
    }
  ],
  "observed_at_ms": 1797168237802,
  "prefix": "Austin, T"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `locations[]` | List of geographic places matching the input prefix. |
| `locations[].admin1_code` | Two-letter state or province abbreviation, such as TX or OK. |
| `locations[].city` | Name of the city, town, or administrative area. |
| `locations[].country_code` | Two-letter ISO country code. |
| `locations[].geoname_id` | Geographical identifier corresponding to the GeoNames database entry. |
| `locations[].lat` | Latitude coordinate of the location in decimal degrees. |
| `locations[].lng` | Longitude coordinate of the location in decimal degrees. |
| `locations[].name` | Full display label including city name, state code, and country. |
| `locations[].population` | Resident population count for the location, or 0 if unrecorded. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the query was processed. |

### Notes

- Unrecognized or unmatched prefix values return an empty locations list.
- Use the formatted place name to populate location filters in [ziprecruiter/search-jobs](/apis/ziprecruiter/search-jobs) or [ziprecruiter/salary](/apis/ziprecruiter/salary).
- Postal codes can return null when matches correspond to municipal or regional boundaries rather than specific ZIP codes.
- Data comes from ZipRecruiter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/suggest-locations.json`](../../../catalog/models/ziprecruiter/suggest-locations.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/suggest-locations
