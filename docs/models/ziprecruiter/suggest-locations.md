# ZipRecruiter Suggest Locations API: pricing, parameters and code examples

`ziprecruiter/suggest-locations` · data API · ZipRecruiter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Resolve a place name to the "City, ST" form that search_jobs, company_jobs and salary take.

## Pricing

- **$0.01 per call** (USD)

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

ZipRecruiter US/Canada location autocomplete (svc/geoac): cities and places matching a prefix with GeoNames id, state/province code, country, coordinates and population.

### When to use

Resolve a place name to the "City, ST" form that search_jobs, company_jobs and salary take. An unknown prefix returns an empty list.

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

### Notes

- Data comes from ZipRecruiter through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/ziprecruiter/suggest-locations.json`](../../../catalog/models/ziprecruiter/suggest-locations.json) · Store page: https://www.sandbase.ai/model/ziprecruiter/suggest-locations
