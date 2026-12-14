# US Census Geographies API: pricing, parameters and code examples

`census/geographies` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Geography resolver.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/geographies", "query": "acs5"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/geographies', {'query': 'acs5'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/geographies", {
  "query": "acs5"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/geographies", sandbase.Params{
	"query": "acs5",
})
```

Same call via the path form: `POST /v1/api/census/geographies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `level` | string |  | Keep only this summary level: us, region, division, state, county, county subdivision, tract, block group, place, metropolitan statistical area/micropolitan statistical area, combined statistical area, urban area,…  |
| `limit` | number |  | Limit.  |
| `query` | string | yes | Query.  |

## Details

The US Census Geographies API resolves geographic text queries—such as states, counties, places, or tracts—into official Census boundaries and identifiers. It requires a text query string, with optional parameters to filter by geographic summary level and limit result counts. The response provides matching entities, FIPS codes, GEO_IDs, and the exact predicate parameters needed to query Census data endpoints.

### Use cases

- Look up FIPS codes and GEO_IDs for a city or county to prepare demographic data requests.
- Extract exact `for` and `in` query predicates needed to filter Census dataset endpoints.
- Verify user-entered geographic names against official US Census geographic entities.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/geographies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "acs5"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `level` | string | No | Keep only this summary level: us, region, division, state, county, county subdivision, tract, block group, place, metropolitan statistical area/micropolitan statistical area, combined statistical area, urban area, public use microdata area, zip code tabulation area, school district (unified), american indian area/alaska native area/hawaiian home land. |
| `limit` | number | No | Limit. |
| `query` | string | Yes | Query. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "count": 0,
  "level": null,
  "next_cursor": null,
  "observed_at_ms": 1797167745049,
  "query": "acs5",
  "records": [],
  "retrieved_at": "2026-12-13T13:15:45Z",
  "schema_version": "1.0.0",
  "source_updated_at": null,
  "source_url": "https://data.census.gov/api/search?q=acs5&services=geos&size=10",
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `complete` | Boolean indicator showing whether the geographic search query ran to completion. |
| `count` | The number of geographic records returned in the response array. |
| `level` | The summary level filter applied to the query, or null if unfiltered. |
| `next_cursor` | Pagination cursor token for fetching the next page of matches, or null if no additional results exist. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds marking when the search was performed. |
| `query` | The text string passed in the request to match against geographic names. |
| `records` | Array of matching Census geography objects containing geographic names, summary levels, and FIPS predicates. |
| `retrieved_at` | ISO 8601 UTC timestamp recording when the response payload was generated. |
| `source_url` | The upstream Census search URL queried to generate the geographic results. |

### Notes

- Use the `level` parameter to restrict results to specific summary tiers like `state`, `county`, `tract`, `place`, or `zip code tabulation area`.
- When a query produces no matches, `records` is an empty list and `count` is 0.
- The resolved geography predicates and FIPS codes can be used to query dataset values in [census/popest-get](/apis/census/popest-get) and [census/saipe-get](/apis/census/saipe-get).
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/geographies.json`](../../../catalog/models/census/geographies.json) · Store page: https://www.sandbase.ai/model/census/geographies
