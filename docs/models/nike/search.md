# Nike Search API: pricing, parameters and code examples

`nike/search` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search Nike US products with query or browse path.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `path` | string |  | Nike /w browse path for the first page. Omit when using cursor. Pattern: ^/w(?:/[A-Za-z0-9-]+)*$.  |
| `count` | number |  | First-page size: 24, 50 or 100. Defaults to 24. Omit when using cursor.  |
| `query` | string |  | Search text for the first page, for example jordans. Omit when using cursor.  |
| `cursor` | string |  | Opaque next_cursor from a previous search. return without query, path or count.  |
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |

## Details

The Nike Search API searches and browses Nike US products, returning item listings, color group groupings, and available facets. It requires either a search query, a browse path, or a pagination cursor to retrieve results.

### Use cases

- Find Nike footwear and apparel matching keyword search terms like 'jordans'.
- Browse catalog categories using structured Nike /w directory paths.
- Retrieve product color variations and search facets for catalog navigation.
- Paginate through complete sets of search results using pagination tokens.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `count` | number | No | First-page size: 24, 50 or 100. Defaults to 24. Omit when using cursor. |
| `country` | string | No | Country. |
| `cursor` | string | No | Opaque next_cursor from a previous search. return without query, path or count. |
| `language` | string | No | Language. |
| `path` | string | No | Nike /w browse path for the first page. Omit when using cursor. Pattern: ^/w(?:/[A-Za-z0-9-]+)*$. |
| `query` | string | No | Search text for the first page, for example jordans. Omit when using cursor. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b5e8d0de1955eea03bd53b7f01a8b1209a5162d588a3fbea75ad370927cfc92e",
      "capability": "products/search",
      "error": {
        "code": "invalid_option",
        "message": "nike-com/search: data must have required property 'cursor', data must have required property 'query', data must have required property 'path', data must matc...",
        "status": 400
      },
      "feedbackRef": "aDR-rrEDbuD",
      "feedbackToken": "v1.WyJiNWU4ZDBkZTE5NTVlZWEwM2JkNTNiN2YwMWE4YjEyMDlhNTE2MmQ1ODhhM2ZiZWE3NWFkMzcwOTI3Y2ZjOTJlIiwibmlrZS1jb20iLCJwcm9kdWN0cy9zZWFyY2giLDE3OTcxNjc4NDld.SmLTFJq-L...",
      "provider": "nike-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response payloads generated for the requested search operation. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the specific API execution record. |
| `alexandria[].capability` | The specific internal operational capability invoked, such as products/search. |
| `alexandria[].error.code` | Machine-readable error classification code when a query validation fails. |
| `alexandria[].error.message` | Detailed textual explanation describing why the submitted input parameters were rejected. |
| `alexandria[].error.status` | HTTP status code integer representing the error state, such as 400. |
| `alexandria[].feedbackRef` | Short tracking identifier string used for referencing this request. |
| `alexandria[].feedbackToken` | Signed token string associated with the request execution. |
| `alexandria[].provider` | The underlying data provider key string for the request, such as nike-com. |

### Notes

- Requests for the first page must include either 'query' or 'path', and can optionally set 'count' to 24, 50, or 100.
- When paginating with 'cursor', do not send 'query', 'path', or 'count' parameters.
- To look up details for a single specific style discovered in search results, use the [nike/product](/apis/nike/product) API.
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/search.json`](../../../catalog/models/nike/search.json) · Store page: https://www.sandbase.ai/model/nike/search
