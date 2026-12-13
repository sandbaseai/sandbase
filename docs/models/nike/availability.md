# Nike Availability API: pricing, parameters and code examples

`nike/availability` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Stock bands per size for one style/color or a product family; no exact inventory counts.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/availability"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/availability', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/availability", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/availability", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/availability` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |
| `group_key` | string |  | Pattern: ^[A-Za-z0-9]{1,64}$.  |
| `style_color` | string |  | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$.  |

## Details

The Nike Availability API returns size-level shipping stock bands for a given Nike item or product family. Requests require either a style/color identifier or a group key, with optional country and language settings. It delivers relative stock status tiers rather than exact inventory unit counts.

### Use cases

- Checking which shoe or apparel sizes are currently orderable for a specific style and color.
- Displaying in-stock size options to shoppers before initiating checkout flows.
- Tracking availability changes over time across an entire product family using a group key.
- Filtering out unavailable sizes when synchronizing external retail product catalogs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/availability" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Country. |
| `group_key` | string | No | Pattern: ^[A-Za-z0-9]{1,64}$. |
| `language` | string | No | Language. |
| `style_color` | string | No | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "2b3222d74c64c690aecb16177e48a00590eb3b0e0fadbe86ea30d5e3d2d3209f",
      "capability": "products/availability",
      "error": {
        "code": "missing_option",
        "message": "products/availability requires one of style_color or group_key.",
        "status": 400
      },
      "feedbackRef": "amQFgl500Dr",
      "feedbackToken": "v1.WyIyYjMyMjJkNzRjNjRjNjkwYWVjYjE2MTc3ZTQ4YTAwNTkwZWIzYjBlMGZhZGJlODZlYTMwZDVlM2QyZDMyMDlmIiwibmlrZS1jb20iLCJwcm9kdWN0cy9hdmFpbGFiaWxpdHkiLDE3OTcxNjc4NDhd.x...",
      "provider": "nike-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | List containing provider response objects and request execution status. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the request execution. |
| `alexandria[].capability` | Name of the invoked endpoint capability, such as products/availability. |
| `alexandria[].error.code` | Machine-readable error classification string indicating why the request failed. |
| `alexandria[].error.message` | Human-readable message describing the error and required parameters. |
| `alexandria[].error.status` | HTTP status code representing the error response as an integer. |
| `alexandria[].feedbackRef` | Short tracking reference string used to report request issues. |
| `alexandria[].feedbackToken` | Encoded security token string representing the feedback session context. |
| `alexandria[].provider` | Identifier string for the underlying platform provider. |

### Notes

- Requests require either style_color (formatted as 6 to 12 alphanumeric characters followed by a hyphen and 3 digits) or group_key (1 to 64 alphanumeric characters).
- Availability is reported as categorized stock bands rather than exact numerical inventory quantities.
- You can discover valid product style/color codes using [nike/search](/apis/nike/search) or retrieve full item attributes using [nike/product](/apis/nike/product).
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/availability.json`](../../../catalog/models/nike/availability.json) · Store page: https://www.sandbase.ai/model/nike/availability
