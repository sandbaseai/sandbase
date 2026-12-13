# Glassdoor Suggest Locations API: pricing, parameters and code examples

`glassdoor/suggest-locations` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Resolve a place name to a Glassdoor location id before search_jobs.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "glassdoor/suggest-locations", "term": "google"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('glassdoor/suggest-locations', {'term': 'google'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("glassdoor/suggest-locations", {
  "term": "google"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "glassdoor/suggest-locations", sandbase.Params{
	"term": "google",
})
```

Same call via the path form: `POST /v1/api/glassdoor/suggest-locations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `term` | string | yes | Place name or prefix, e.g. "new york" or "austin". Must contain a non-whitespace character.  |

## Details

Glassdoor location autocomplete (the site header's location box): cities, states and countries matching a term, each with the location_id and location_type that search_jobs takes, plus city, state, state abbreviation, country and ISO country code.

### When to use

Resolve a place name to a Glassdoor location id before search_jobs. Returns an empty list for an unknown term.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/glassdoor/suggest-locations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"term": "google"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `term` | string | Yes | Place name or prefix, e.g. "new york" or "austin". Must contain a non-whitespace character. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "locations": [
    {
      "city": "New York",
      "country": "United States",
      "country_code": "US",
      "country_id": 1,
      "location_id": 1132348,
      "location_type": "C",
      "long_name": "New York, NY (US)",
      "metro_id": 615,
      "name": "New York, NY",
      "state": "New York State",
      "state_abbreviation": "NY",
      "state_id": 428
    }
  ],
  "observed_at_ms": 1791944804445,
  "source_url": "https://www.glassdoor.com/autocomplete/location?term=new%20york&locationTypeFilters=CITY,STATE,COUNTRY&caller=site-header",
  "term": "new york"
}
```

### Notes

- Data comes from Glassdoor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/suggest-locations.json`](../../../catalog/models/glassdoor/suggest-locations.json) · Store page: https://www.sandbase.ai/model/glassdoor/suggest-locations
