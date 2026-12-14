# Influencers.club Dictionary Sub Niche API: pricing, parameters and code examples

`influencers-club/dictionary-sub-niche` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Sub-Niche.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-sub-niche"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-sub-niche', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/dictionary-sub-niche", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/dictionary-sub-niche", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-sub-niche` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |
| `platform` | string |  | Platform.  |

## Details

The Influencers.club Dictionary Sub Niche API returns a standardized list of creator sub-niche classification labels. It accepts optional parameters to filter results by search keyword, target platform, and pagination offset. Responses are delivered as a flat JSON array of strings.

### Use cases

- Populate category filter dropdowns and multi-select menus in creator search dashboards.
- Validate creator specialty tags against standardized taxonomy labels before indexing.
- Power autocomplete suggestions as users type creator niche search terms.
- Map granular creator categories to platform-specific taxonomy alongside top-level niches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-sub-niche" \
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
  "3D Modeling"
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | A creator sub-niche classification label returned as a plain text string. |

### Notes

- Accepts optional JSON request parameters: string 'search' for keyword matching, string 'platform' for platform-specific taxonomies, and integer 'offset' for pagination.
- Returns an empty array [] if no sub-niches match the provided search or platform criteria.
- For top-level creator categories, query the related [influencers-club/dictionary-niche](/apis/influencers-club/dictionary-niche) endpoint.
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-sub-niche.json`](../../../catalog/models/influencers-club/dictionary-sub-niche.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-sub-niche
