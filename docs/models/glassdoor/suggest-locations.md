# Glassdoor Suggest Locations API: pricing, parameters and code examples

`glassdoor/suggest-locations` · data API · Glassdoor · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Resolve a place name to a Glassdoor location id before search_jobs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Glassdoor Suggest Locations API returns autocomplete suggestions for cities, states, and countries matching a search query. It requires a string search term and outputs matching geographic entities with their respective identifiers and types. You can use these identifiers to configure location filters for job searches.

### Use cases

- Populating location autocomplete drop-downs as users type a place name into a search bar.
- Resolving user-entered city or country names into Glassdoor location IDs before querying job listings.
- Validating whether an entered location string matches a known geographic entity in Glassdoor.
- Mapping place names to standardized state abbreviations and ISO country codes.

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

### Response fields

| Field | Meaning |
|---|---|
| `locations` | List of geographic location matches for the search term. |
| `term` | The search term supplied in the request. |
| `observed_at_ms` | Unix timestamp in milliseconds recording when the response was observed. |
| `source_url` | The Glassdoor URL queried to produce the autocomplete results. |

### Notes

- The `term` parameter must contain at least one non-whitespace character.
- Terms that yield no matches return an empty array in `locations`.
- Pass the resulting `location_id` and `location_type` directly to [glassdoor/search-jobs](/apis/glassdoor/search-jobs) to filter listings by place.
- To retrieve search suggestions for job titles and skills instead of places, use [glassdoor/suggest-keywords](/apis/glassdoor/suggest-keywords).
- Data comes from Glassdoor and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/glassdoor/suggest-locations.json`](../../../catalog/models/glassdoor/suggest-locations.json) · Store page: https://www.sandbase.ai/model/glassdoor/suggest-locations
