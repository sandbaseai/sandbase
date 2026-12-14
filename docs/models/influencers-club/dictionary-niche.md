# Influencers.club Dictionary Niche API: pricing, parameters and code examples

`influencers-club/dictionary-niche` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Niche.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-niche"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-niche', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/dictionary-niche", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/dictionary-niche", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-niche` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |
| `platform` | string |  | Platform.  |

## Details

The Influencers.club Dictionary Niche API returns a list of standardized niche and category names used to classify content creators. It accepts optional request parameters including a text search query, an offset integer for pagination, and a platform identifier. When called with an empty request body, it returns an array of all available top-level niche labels.

### Use cases

- Populate category dropdown menus and filter controls in creator discovery dashboards.
- Validate niche filter values before submitting discovery and search API requests.
- Provide typeahead search suggestions for industry verticals using the search query parameter.
- Map internal product categories to standardized influencer niche classifications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-niche" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `search` | string | No | Search. |
| `offset` | number | No | Offset. |
| `platform` | string | No | Platform. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  "Adult Content"
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | Standardized niche vertical name representing a broad creator domain. |
| `[]` | Plain-text category label, such as Arts & Design or Automotive & Transportation. |
| `[]` | Top-level classifier string used as an input filter for creator discovery endpoints. |
| `[]` | Dictionary taxonomy term identifying an industry vertical. |
| `[]` | Valid classifier value applicable to specific platforms via the platform query parameter. |

### Notes

- Pagination is controlled manually using the numeric offset parameter.
- Results can be filtered by keyword using the search parameter, or restricted to a specific network using the platform parameter.
- An empty request payload returns the full list of top-level niche categories.
- To access more granular categories under each vertical, query [influencers-club/dictionary-sub-niche](/apis/influencers-club/dictionary-sub-niche).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-niche.json`](../../../catalog/models/influencers-club/dictionary-niche.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-niche
