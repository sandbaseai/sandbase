# Influencers.club Dictionary Audience Brand Categories API: pricing, parameters and code examples

`influencers-club/dictionary-audience-brand-categories` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Audience Brand Categories.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-audience-brand-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-audience-brand-categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/dictionary-audience-brand-categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/dictionary-audience-brand-categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-audience-brand-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |

## Details

This API returns a dictionary list of audience brand category names used for influencer audience segmentation. It accepts an optional string parameter to filter categories by name and an offset parameter to paginate through results. When called without parameters, it returns the default list of available category objects.

### Use cases

- Populate category selection filters in influencer discovery platforms.
- Map audience brand affinity classifications to internal marketing taxonomies.
- Provide autocomplete suggestions for audience category search inputs.
- Validate brand category parameters before submitting audience search queries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-audience-brand-categories" \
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

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "name": "Electronics & Computers"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | The root JSON array containing audience brand category objects. |
| `[].name` | The audience brand category label, returned as a string. |

### Notes

- Pagination is controlled manually using the numeric `offset` parameter to skip a designated number of records.
- Search filtering is supported via the `search` string parameter to match category names.
- If no categories match the search criteria or the offset exceeds available results, the API returns an empty array.
- For individual brand lookups rather than broad categories, refer to [influencers-club/dictionary-audience-brand-names](/apis/influencers-club/dictionary-audience-brand-names).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-audience-brand-categories.json`](../../../catalog/models/influencers-club/dictionary-audience-brand-categories.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-audience-brand-categories
