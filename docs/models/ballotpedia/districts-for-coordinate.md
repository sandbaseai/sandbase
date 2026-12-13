# Ballotpedia Districts For Coordinate API: pricing, parameters and code examples

`ballotpedia/districts-for-coordinate` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Coordinate to district identifiers and date-specific boundaries.

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "a70e54feb0beb0257472cfaff88585f7519e80b93780b4597a265da378e646ed",
      "capability": "districts/districts_for_coordinate",
      "error": {
        "code": "not_found",
        "message": "Ballotpedia has no district coverage at lat 10, long 10 (outside the US or unmapped)",
        "status": 404
      },
      "feedbackRef": "a_5ZK4B5-T7",
      "feedbackToken": "v1.WyJhNzBlNTRmZWIwYmViMDI1NzQ3MmNmYWZmODg1ODVmNzUxOWU4MGI5Mzc4MGI0NTk3YTI2NWRhMzc4ZTY0NmVkIiwiYmFsbG90cGVkaWEtb3JnIiwiZGlzdHJpY3RzL2Rpc3RyaWN0c19mb3JfY29vcm...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "ballotpedia-org",
      "providerRequestId": "c4bcbc26-f584-4297-b770-cc24d0bdad2e",
      "workflowRunId": "c4bcbc26-f584-4297-b770-cc24d0bdad2e"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Ballotpedia through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/districts-for-coordinate.json`](../../../catalog/models/ballotpedia/districts-for-coordinate.json) · Store page: https://www.sandbase.ai/model/ballotpedia/districts-for-coordinate
