# Ballotpedia Officeholders For Coordinate API: pricing, parameters and code examples

`ballotpedia/officeholders-for-coordinate` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Who represents this location right now.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "ballotpedia/officeholders-for-coordinate", "lat": 10, "long": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('ballotpedia/officeholders-for-coordinate', {'lat': 10, 'long': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("ballotpedia/officeholders-for-coordinate", {
  "lat": 10,
  "long": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "ballotpedia/officeholders-for-coordinate", sandbase.Params{
	"lat": 10,
	"long": 10,
})
```

Same call via the path form: `POST /v1/api/ballotpedia/officeholders-for-coordinate` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `lat` | number | yes | Lat.  |
| `long` | number | yes | Long.  |

## Details

Current officeholders for a coordinate from Ballotpedia's Who Represents Me: districts (congressional, state legislative, state, and local where Ballotpedia covers it) with their offices and the people currently holding them, with party, Ballotpedia article URL and photo. Returns not_found for a coordinate outside Ballotpedia's US coverage.

### When to use

Who represents this location right now. For districts and elections use districts_for_coordinate.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/ballotpedia/officeholders-for-coordinate" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"lat": 10, "long": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `lat` | number | Yes | Lat. |
| `long` | number | Yes | Long. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "district_count": 4,
  "districts": [
    {
      "id": 430,
      "name": "Wisconsin District 2",
      "offices": [
        {
          "branch": "Legislative",
          "id": 10859,
          "level": "Federal",
          "name": "U.S. House Wisconsin District 2",
          "officeholders": [
            {
              "last_name": "Pocan",
              "name": "Mark Pocan",
              "partisan_affiliation_code": 2,
              "party": "Democratic Party",
              "person_id": 37193,
              "photo_url": "https://s3.amazonaws.com/ballotpedia-api4/files/thumbs/200/300/400px-Mark_Pocan_official_photo.jpg",
              "status": "Current",
              "url": "https://ballotpedia.org/Mark_Pocan"
            }
          ]
        }
      ],
      "precise_boundary": true,
      "state": "WI",
      "type": "Congress"
    }
  ],
  "lat": 43.07545298388,
  "long": -89.388080960786,
  "observed_at_ms": 1790230423973,
  "office_count": 11,
  "officeholder_count": 18,
  "source_url": "https://api4.ballotpedia.org/wrm_redistricting?long=-89.388080960786&lat=43.07545298388"
}
```

### Notes

- Data comes from Ballotpedia and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/officeholders-for-coordinate.json`](../../../catalog/models/ballotpedia/officeholders-for-coordinate.json) · Store page: https://www.sandbase.ai/model/ballotpedia/officeholders-for-coordinate
