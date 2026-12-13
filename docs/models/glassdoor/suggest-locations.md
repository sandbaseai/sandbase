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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "locations": [],
  "observed_at_ms": 1797150586897,
  "source_url": "https://www.glassdoor.com/autocomplete/location?term=google&locationTypeFilters=CITY,STATE,COUNTRY&caller=site-header",
  "term": "google"
}
```

### Notes

- Data comes from Glassdoor through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/suggest-locations.json`](../../../catalog/models/glassdoor/suggest-locations.json) · Store page: https://www.sandbase.ai/model/glassdoor/suggest-locations
