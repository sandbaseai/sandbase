# Ballotpedia Officeholders For Coordinate API: pricing, parameters and code examples

`ballotpedia/officeholders-for-coordinate` · data API · Ballotpedia · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Who represents this location right now.

## Pricing

- **$0.01 per call** (USD)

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

This API returns the current elected officials representing a given location across US congressional, state legislative, state, and covered local districts. It accepts latitude and longitude coordinates and returns the sitting officeholders along with their party affiliations, Ballotpedia article URLs, and photos. Coordinates located outside of Ballotpedia's coverage area return a not_found response.

### Use cases

- Displaying the current federal, state, and local representatives for a user's GPS coordinates.
- Targeting constituent messaging by identifying the sitting officials for a specific location.
- Enriching civic portals with profile photos and Ballotpedia article links for active representatives.
- Verifying the party affiliation and district offices of incumbents for geographic reporting.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "56b00983bfb61aaa0ee15e00fc69e62c09627a395352f91550a641e1ef085b58",
      "capability": "districts/officeholders_for_coordinate",
      "error": {
        "code": "not_found",
        "message": "Ballotpedia's Who Represents Me has no districts at lat 10, long 10",
        "status": 404
      },
      "feedbackRef": "a4zj4_c4Tgv",
      "feedbackToken": "v1.WyI1NmIwMDk4M2JmYjYxYWFhMGVlMTVlMDBmYzY5ZTYyYzA5NjI3YTM5NTM1MmY5MTU1MGE2NDFlMWVmMDg1YjU4IiwiYmFsbG90cGVkaWEtb3JnIiwiZGlzdHJpY3RzL29mZmljZWhvbGRlcnNfZm9yX2...",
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
      "providerRequestId": "56887163-ac97-4acb-b3f7-62546d0bef62",
      "workflowRunId": "56887163-ac97-4acb-b3f7-62546d0bef62"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing execution details and query results for the requested coordinates. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the request execution. |
| `alexandria[].capability` | The specific capability executed, here 'districts/officeholders_for_coordinate'. |
| `alexandria[].error.code` | Machine-readable error string, such as 'not_found' when no districts exist at the location. |
| `alexandria[].error.message` | Text explanation of the error, specifying the coordinates queried. |
| `alexandria[].error.status` | Numeric HTTP error code, such as 404 for missing district coverage. |
| `alexandria[].provider` | Identifier string for the source provider, set to 'ballotpedia-org'. |
| `alexandria[].providerRequestId` | UUID tracking the query execution with the upstream provider. |
| `alexandria[].workflowRunId` | UUID identifying the specific workflow run. |

### Notes

- Coordinates must be supplied as decimal numbers in the `lat` and `long` request body parameters.
- Coordinates outside of covered United States jurisdictions will return a 404 status with a 'not_found' error code.
- If you only have a street address, resolve it to coordinates first using [ballotpedia/geocode-address](/apis/ballotpedia/geocode-address).
- To view upcoming elections and district boundaries for coordinates instead of current officeholders, use [ballotpedia/districts-for-coordinate](/apis/ballotpedia/districts-for-coordinate).
- Data comes from Ballotpedia and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ballotpedia/officeholders-for-coordinate.json`](../../../catalog/models/ballotpedia/officeholders-for-coordinate.json) · Store page: https://www.sandbase.ai/model/ballotpedia/officeholders-for-coordinate
