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

Labeled sizes and shipping stock bands for one style/color or a product family. No exact inventory quantities.

### When to use

Stock bands per size for one style/color or a product family; no exact inventory counts.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_count": 18,
  "count": 24,
  "country": "US",
  "group_key": "w9HO9jOz",
  "language": "en",
  "observed_at_ms": 1757300000000,
  "sizes": [
    {
      "available": false,
      "group_label": "Adults",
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

### Notes

- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/availability.json`](../../../catalog/models/nike/availability.json) · Store page: https://www.sandbase.ai/model/nike/availability
