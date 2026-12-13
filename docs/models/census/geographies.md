# US Census Geographies API: pricing, parameters and code examples

`census/geographies` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Geography resolver.

## Pricing

- **$0.01 per call** (USD)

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

Geography resolver. Input: a place, county, state, tract or other geography name (e.g. 'Travis County, Texas'). Returns matching Census geographies with summary level, GEO_ID, FIPS parts and the exact `for`/`in` predicates to pass to `data`.

### When to use

Geography resolver. Input: a place, county, state, tract or other geography name (e.g. 'Travis County, Texas'). Returns matching Census geographies with summary level, GEO_ID, FIPS parts and the exact `for`/`in` predicates to pass to `data`.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "count": 4,
  "level": null,
  "next_cursor": null,
  "observed_at_ms": 1789084800000,
  "query": "San Francisco",
  "records": [
    {
      "fips": {
        "county": "075",
        "state": "06"
      },
      "for": "county:075",
      "geo_id": "0500000US06075",
      "in": [
        "state:06"
      ],
      "level": "county",
      "record_id": "0500000US06075",
      "selected": true,
      "source_url": "https://data.census.gov/api/search?q=San%20Francisco&services=geos&size=10",
      "sumlevel": "050",
      "title": "San Francisco County, California",
      "ucgid": "050XX00US06075"
    }
  ],
  "retrieved_at": "2026-09-11T00:00:00Z",
  "schema_version": "1.0.0",
  "source_updated_at": null,
  "source_url": "https://data.census.gov/api/search?q=San%20Francisco&services=geos&size=10",
  "warnings": [
    "skipped `San Francisco city, California` (E600000US0607567000): summary level not supported by `data`"
  ]
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/geographies.json`](../../../catalog/models/census/geographies.json) · Store page: https://www.sandbase.ai/model/census/geographies
