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
  -d '{"model": "ballotpedia/districts-for-coordinate", "lat": 10, "long": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ballotpedia/districts-for-coordinate', {'lat': 10, 'long': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ballotpedia/districts-for-coordinate", {
  "lat": 10,
  "long": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ballotpedia/districts-for-coordinate", sandbase.Params{
	"lat": 10,
	"long": 10,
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

Every political district Ballotpedia places a coordinate in, per election date: federal, state, congressional, state legislative, county, county subdivision, city/town, city council ward, school district, judicial district and their subdivisions. Districts are listed per election (boundaries as they applied on that date) and as a deduplicated set with the election dates each district appears on. Upcoming elections only by default; include_historical adds every election since 2022.

### When to use

Coordinate to district identifiers and date-specific boundaries. Use the election dates returned here as input to ballot_for_date.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ballotpedia/districts-for-coordinate" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"lat": 10, "long": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `include_historical` | boolean | No | Also return past elections (since 2022) with the districts as drawn on each date. Larger response. |
| `lat` | number | Yes | Latitude in decimal degrees (WGS84). |
| `long` | number | Yes | Longitude in decimal degrees (WGS84). |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "district_count": 11,
  "districts": [
    {
      "election_dates": [
        "2022-11-08"
      ],
      "id": 430,
      "name": "Wisconsin District 2",
      "precise_boundary": true,
      "type": "Congress"
    }
  ],
  "election_count": 14,
  "elections": [
    {
      "candidate_lists_complete": true,
      "date": "2022-11-08",
      "districts": [
        {
          "ballot_measure_count": 3,
          "id": 13889,
          "name": "Dane",
          "precise_boundary": true,
          "race_count": 2,
          "type": "County"
        }
      ]
    }
  ],
  "include_historical": true,
  "lat": 43.07545298388,
  "long": -89.388080960786,
  "observed_at_ms": 1790230413569,
  "polling_place_locator_url": "https://myvote.wi.gov/en-us/Find-My-Polling-Place",
  "source_url": "https://api4.ballotpedia.org/myvote_redistricting_with_historical?long=-89.388080960786&lat=43.07545298388&include_volunteer=true&include_historical=true",
  "state": {
    "abbreviation": "WI",
    "id": 562,
    "name": "Wisconsin"
  }
}
```

### Notes

- Data comes from Ballotpedia and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/districts-for-coordinate.json`](../../../catalog/models/ballotpedia/districts-for-coordinate.json) · Store page: https://www.sandbase.ai/model/ballotpedia/districts-for-coordinate
