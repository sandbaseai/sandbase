# Influencers.club Dictionary Audience Brand Names API: pricing, parameters and code examples

`influencers-club/dictionary-audience-brand-names` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Audience Brand Names.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-audience-brand-names"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-audience-brand-names', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/dictionary-audience-brand-names", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/dictionary-audience-brand-names", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-audience-brand-names` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |

## Details

This API returns a list of brand names recognized by the platform for audience affinity and demographic targeting. It accepts an optional search string to filter brand names by keyword and an optional numeric offset for pagination. When called with an empty request body, it returns the default set of audience brand entries.

### Use cases

- Populate brand name autocomplete suggestions in audience demographic filter interfaces.
- Normalize user-submitted brand keywords against supported platform audience brand names.
- Look up supported brand targets before configuring creator discovery queries.
- Page through the complete directory of audience brand names using offset increments.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-audience-brand-names" \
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
    "name": "Apple"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | Root array containing matching audience brand objects. |
| `[].name` | The recognized name of the brand represented as a string. |

### Notes

- The search parameter accepts a string query to filter brands by keyword, and offset accepts a number for explicit pagination.
- The endpoint returns an empty array when no brand names match the search query or when the offset exceeds total available records.
- For related brand taxonomies, see [influencers-club/dictionary-audience-brand-categories](/apis/influencers-club/dictionary-audience-brand-categories) or general creator brand references via [influencers-club/dictionary-brands](/apis/influencers-club/dictionary-brands).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-audience-brand-names.json`](../../../catalog/models/influencers-club/dictionary-audience-brand-names.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-audience-brand-names
