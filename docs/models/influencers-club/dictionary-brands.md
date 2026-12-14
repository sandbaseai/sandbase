# Influencers.club Dictionary Brands API: pricing, parameters and code examples

`influencers-club/dictionary-brands` · data API · Influencers.club · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Brands.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-brands"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('influencers-club/dictionary-brands', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("influencers-club/dictionary-brands", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "influencers-club/dictionary-brands", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/influencers-club/dictionary-brands` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `exact` | boolean |  | Exact.  |
| `limit` | number |  | Limit.  |
| `offset` | number |  | Offset.  |
| `search` | string |  | Search.  |

## Details

The Influencers.club Dictionary Brands API returns a list of standardized brand identifiers, including display names and social handles. It accepts optional search query strings, pagination parameters, and matching flags to filter brand records. Use this endpoint to map brand names to recognized platform entries.

### Use cases

- Populate brand autocomplete search inputs in marketing platforms.
- Resolve raw brand names to standardized social media usernames.
- Validate brand keywords before querying creator discovery endpoints.
- Build reference lists for tracking brand sponsorship associations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/influencers-club/dictionary-brands" \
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
| `limit` | number | No | Limit. |
| `exact` | boolean | No | Exact. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "cleaned": "Nike",
    "full_name": "Nike",
    "username": "nike"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[]` | An array containing brand dictionary records. |
| `[].cleaned` | A normalized, title-cased version of the brand name with stripped punctuation. |
| `[].full_name` | The official or display name of the brand, including standard casing and punctuation. |
| `[].username` | The primary social platform handle associated with the brand, formatted as a lowercase string. |

### Notes

- Pagination is handled manually via the numeric `offset` and `limit` query parameters.
- Set the `exact` boolean parameter to `true` to restrict results to strict matches against the `search` string.
- To look up related marketing taxonomy values, reference [influencers-club/dictionary-audience-brand-names](/apis/influencers-club/dictionary-audience-brand-names) or [influencers-club/dictionary-audience-brand-categories](/apis/influencers-club/dictionary-audience-brand-categories).
- Data comes from Influencers.club and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/influencers-club/dictionary-brands.json`](../../../catalog/models/influencers-club/dictionary-brands.json) · Store page: https://www.sandbase.ai/model/influencers-club/dictionary-brands
