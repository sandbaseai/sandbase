# Nike Product API: pricing, parameters and code examples

`nike/product` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

One known style/color or a nike.com/t/ product URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nike/product"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('nike/product', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("nike/product", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "nike/product", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/nike/product` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Url.  |
| `country` | string |  | Country.  |
| `language` | string |  | Language.  |
| `style_color` | string |  | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$.  |
| `include_family` | boolean |  | Include family.  |

## Details

The Nike Product API returns comprehensive product specifications, pricing, labeled sizes, and stock availability for an individual Nike item. Queries require either a direct Nike product URL or a style/color identifier code. Setting the family flag optionally expands the response to include related variants in the product family.

### Use cases

- Retrieving localized pricing and labeled size options using a known style-color identifier.
- Importing complete product descriptions and specifications from a direct nike.com product URL.
- Fetching the entire variant family linked to a primary sneaker or apparel model.
- Checking current item-level stock state alongside full catalog metadata.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/product" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | Country. |
| `include_family` | boolean | No | Include family. |
| `language` | string | No | Language. |
| `style_color` | string | No | Pattern: ^[A-Z0-9]{6,12}-[0-9]{3}$. |
| `url` | string | No | Url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "8f179c4fb0a7d6cd1a9e25c4615d13a869b3c2a101845fe6a5f519611db69a85",
      "capability": "products/product",
      "error": {
        "code": "missing_option",
        "message": "products/product requires one of style_color or url.",
        "status": 400
      },
      "feedbackRef": "aBDiuufKG0S",
      "feedbackToken": "v1.WyI4ZjE3OWM0ZmIwYTdkNmNkMWE5ZTI1YzQ2MTVkMTNhODY5YjNjMmExMDE4NDVmZTZhNWY1MTk2MTFkYjY5YTg1IiwibmlrZS1jb20iLCJwcm9kdWN0cy9wcm9kdWN0IiwxNzk3MTY3ODQ4XQ.ReHXk5v...",
      "provider": "nike-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of response payloads, status indicators, and execution records. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal execution tracking identifier. |
| `alexandria[].capability` | Provider operation invoked, such as products/product. |
| `alexandria[].provider` | Underlying data service identifier, represented as nike-com. |
| `alexandria[].feedbackRef` | Short alphanumeric tracking reference string for query feedback. |
| `alexandria[].feedbackToken` | Base64-encoded authentication token associated with the feedback reference. |
| `alexandria[].error.code` | Machine-readable error identifier string, such as missing_option. |
| `alexandria[].error.message` | Human-readable explanation describing why the request could not be completed. |
| `alexandria[].error.status` | Standard HTTP error status integer returned by the processing service. |

### Notes

- Requests must supply at least one target locator: either a style_color adhering to the pattern ^[A-Z0-9]{6,12}-[0-9]{3}$ or a valid product url.
- Regional pricing and catalog translations can be targeted by supplying standard country (e.g., US) and language (e.g., en) codes.
- For multi-item catalog discovery rather than single-product lookup, use [nike/search](/apis/nike/search), or use [nike/availability](/apis/nike/availability) when you only need size-level inventory status.
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/product.json`](../../../catalog/models/nike/product.json) · Store page: https://www.sandbase.ai/model/nike/product
