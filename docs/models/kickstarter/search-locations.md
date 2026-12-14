# Kickstarter Search Locations API: pricing, parameters and code examples

`kickstarter/search-locations` · data API · Kickstarter · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Turn a city or region name into a `woe_id` before filtering search_projects by location.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "kickstarter/search-locations", "term": "austin"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('kickstarter/search-locations', {'term': 'austin'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("kickstarter/search-locations", {
  "term": "austin"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "kickstarter/search-locations", sandbase.Params{
	"term": "austin",
})
```

Same call via the path form: `POST /v1/api/kickstarter/search-locations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `term` | string | yes | Place name prefix, e.g. `austin`, `berlin`.  |

## Details

Location autocomplete behind the discover location filter (GET /locations/search?searchable=true&term=): up to 20 places with their WOE id (`woe_id` for search_projects), slug (/discover/places/{slug}), display names, country, state and type.

### When to use

Turn a city or region name into a `woe_id` before filtering search_projects by location.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/kickstarter/search-locations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"term": "austin"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `term` | string | Yes | Place name prefix, e.g. `austin`, `berlin`. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 20,
  "locations": [
    {
      "country": "US",
      "discover_url": "https://www.kickstarter.com/discover/places/austin-tx",
      "displayable_name": "Austin, TX",
      "expanded_country": "United States",
      "id": 2357536,
      "is_root": false,
      "localized_name": "Austin",
      "name": "Austin",
      "short_name": "Austin, TX",
      "slug": "austin-tx",
      "state": "TX",
      "type": "Town"
    }
  ],
  "observed_at_ms": 1797196958631,
  "term": "austin",
  "total_hits": 106082
}
```

### Notes

- Data comes from Kickstarter and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/kickstarter/search-locations.json`](../../../catalog/models/kickstarter/search-locations.json) · Store page: https://www.sandbase.ai/model/kickstarter/search-locations
