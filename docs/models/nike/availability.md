# Nike Availability API: pricing, parameters and code examples

`nike/availability` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Stock bands per size for one style/color or a product family; no exact inventory counts.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Nike Availability API returns size-level stock availability bands and identifiers for specific products or product families. It requires either a style-color code or a group key, with optional country and language codes to localize size descriptions. The endpoint provides qualitative stock status indicators rather than exact unit counts.

### Use cases

- Verify whether a specific shoe or apparel size is in stock before rendering purchasing options.
- Track out-of-stock transitions across all sizing variants for a given style code.
- Map localized size labels and GTINs to internal catalog SKUs.
- Query inventory status across grouped variant families using a single group key.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/availability" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"style_color": "IV6045-451"}'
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
  "available_count": 1,
  "count": 24,
  "country": "US",
  "group_key": "w9HO9jOz",
  "language": "en",
  "observed_at_ms": 1797262599448,
  "sizes": [
    {
      "available": false,
      "group_label": null,
      "gtin": "00198963076740",
      "label": "4",
      "localized_label": "M 4 / W 5.5",
      "sku_id": "38dfcbab-c9c8-54df-89a0-5083dafc5a13",
      "stock_level": "OOS",
      "style_color": "IV6045-451"
    }
  ],
  "style_color": "IV6045-451",
  "unknown_count": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `available_count` | The total number of size variants currently available to purchase. |
| `count` | The total number of size variants listed for the style. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the inventory state was recorded. |
| `sizes[].available` | A boolean indicating whether the specific size variant is available for purchase. |
| `sizes[].gtin` | The 14-digit Global Trade Item Number for the size variant. |
| `sizes[].localized_label` | The customer-facing size label formatted according to the requested region, such as combined gender sizing. |
| `sizes[].sku_id` | The unique UUID representing the specific product SKU. |
| `sizes[].stock_level` | The inventory status band for the size, such as 'OOS' for out of stock. |

### Notes

- The `style_color` parameter requires a hyphenated string matching the pattern `^[A-Z0-9]{6,12}-[0-9]{3}$` (for example, `IV6045-451`).
- Inventory data is represented as qualitative stock bands such as 'OOS' rather than numeric stock counts.
- To retrieve catalog descriptions, media, and pricing for a style, use the [nike/product](/apis/nike/product) API.
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/availability.json`](../../../catalog/models/nike/availability.json) · Store page: https://www.sandbase.ai/model/nike/availability
