# Ballotpedia Districts For Coordinate API: pricing, parameters and code examples

`ballotpedia/districts-for-coordinate` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Coordinate to district identifiers and date-specific boundaries.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/districts-for-coordinate", "lat": 43.07545298388, "long": -89.388080960786}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ballotpedia/districts-for-coordinate', {'lat': 43.07545298388, 'long': -89.388080960786})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ballotpedia/districts-for-coordinate", {
  "lat": 43.07545298388,
  "long": -89.388080960786
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ballotpedia/districts-for-coordinate", sandbase.Params{
	"lat": 43.07545298388,
	"long": -89.388080960786,
})
```

Same call via the path form: `POST /v1/api/ballotpedia/districts-for-coordinate` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lat` | number | yes | Latitude in decimal degrees (WGS84).  |
| `long` | number | yes | Longitude in decimal degrees (WGS84).  |
| `include_historical` | boolean |  | Also return past elections (since 2022) with the districts as drawn on each date. Larger response.  |

## Details

This API returns all political districts covering a specific geographic coordinate across upcoming and past elections. It requires latitude and longitude coordinates in decimal degrees, with an optional flag to include historical elections back to 2022. Results include federal, state, county, municipal, school, and judicial districts organized both as a deduplicated list and grouped by election date.

### Use cases

- Determine which political jurisdictions and school districts an address belongs to based on its coordinates.
- Retrieve upcoming election dates for a location to query detailed ballot information.
- Track redistricting changes over time by comparing district boundaries across historical election cycles.
- Provide voters with their local polling place locator URL alongside their district information.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ballotpedia/districts-for-coordinate" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"lat": 43.07545298388, "long": -89.388080960786}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_historical` | boolean | No | Also return past elections (since 2022) with the districts as drawn on each date. Larger response. |
| `lat` | number | Yes | Latitude in decimal degrees (WGS84). |
| `long` | number | Yes | Longitude in decimal degrees (WGS84). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "district_count": 1,
  "districts": [
    {
      "election_dates": [
        "2027-02-16"
      ],
      "id": 562,
      "name": "Wisconsin",
      "precise_boundary": true,
      "type": "State"
    }
  ],
  "election_count": 1,
  "elections": [
    {
      "candidate_lists_complete": false,
      "date": "2027-02-16",
      "districts": [
        {
          "ballot_measure_count": 0,
          "id": 562,
          "name": "Wisconsin",
          "precise_boundary": true,
          "race_count": 1,
          "type": "State"
        }
      ]
    }
  ],
  "include_historical": false,
  "lat": 43.07545298388,
  "long": -89.388080960786,
  "observed_at_ms": 1797262485478,
  "polling_place_locator_url": "https://myvote.wi.gov/en-us/Find-My-Polling-Place",
  "source_url": "https://api4.ballotpedia.org/myvote_redistricting_with_historical?long=-89.388080960786&lat=43.07545298388&include_volunteer=true",
  "state": {
    "abbreviation": "WI",
    "id": 562,
    "name": "Wisconsin"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `district_count` | Total number of unique political districts that cover the specified coordinate. |
| `districts[].id` | Unique integer identifier for the political district. |
| `districts[].name` | Official name of the political district or jurisdiction. |
| `districts[].type` | Category of the jurisdiction, such as State, Congressional, or School District. |
| `districts[].election_dates[]` | Election dates (in YYYY-MM-DD format) on which this district appears on the ballot. |
| `elections[].date` | Date of the election in YYYY-MM-DD format. |
| `elections[].candidate_lists_complete` | Boolean indicating whether the candidate lists for that election date are finalized. |
| `elections[].districts[].race_count` | Number of active races scheduled for that specific district on that election date. |
| `polling_place_locator_url` | Direct URL to the official state or local tool for locating the polling place. |
| `state.abbreviation` | Two-letter postal abbreviation of the state covering the coordinate. |

### Notes

- Coordinates must be supplied in standard WGS84 decimal degrees using the `lat` and `long` parameters.
- If you only have a street address, convert it to coordinates first using [ballotpedia/geocode-address](/apis/ballotpedia/geocode-address).
- Setting `include_historical` to true returns every election and boundary layout active since 2022, which significantly increases response payload size.
- To retrieve the current representatives for the returned area rather than upcoming district races, use [ballotpedia/officeholders-for-coordinate](/apis/ballotpedia/officeholders-for-coordinate).
- Data comes from Ballotpedia and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/districts-for-coordinate.json`](../../../catalog/models/ballotpedia/districts-for-coordinate.json) · Store page: https://www.sandbase.ai/model/ballotpedia/districts-for-coordinate
