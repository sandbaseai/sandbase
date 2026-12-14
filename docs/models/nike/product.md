# Nike Product API: pricing, parameters and code examples

`nike/product` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

One known style/color or a nike.com/t/ product URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Product details, prices, labeled sizes and stock by style/color or Nike URL; optionally include family variants.

### When to use

One known style/color or a nike.com/t/ product URL. Use search for discovery, availability for stock only.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available": true,
  "brand": "Jordan",
  "color": "Obsidian/Grey Fog/Pink Foam/Obsidian",
  "colors": [
    {
      "hex": "1F4090",
      "name": "Blue",
      "type": "SIMPLE"
    }
  ],
  "country": "US",
  "description_html": "<div class=\"pi-tier3\"><div class=\"pi-pdpmainbody\"><p><b>&nbsp;</b></p><br><p>Inspired by the original that debuted in 1985, the Air Jordan 1 Low offers a cle...",
  "family": {
    "colorway_images": [
      {
        "alt": "Jordan 1 Low Alt Baby/Toddler Shoes",
        "portrait": "https://static.nike.com/a/images/t_default/u_126ab356-44d8-4a06-89b4-fcdcc8df0245,c_scale,fl_relative,w_1.0,h_1.0,fl_layer_apply/09d89ff9-a8ff-466f-8d8d-7514...",
        "square": "https://static.nike.com/a/images/t_default/u_126ab356-44d8-4a06-89b4-fcdcc8df0245,c_scale,fl_relative,w_1.0,h_1.0,fl_layer_apply/8c78a3ae-49fc-4d2e-a7e8-0558...",
        "style_color": "DR9747-404"
      }
    ],
    "group_key": "w9HO9jOz",
    "groups": [
      {
        "label": "Baby/Toddler",
        "variants": [
          {
            "color": "Black/White/Pink Gaze",
            "group_key": "w9HO9jOz",
            "price": {
              "currency": "USD",
              "current": 40.97,
              "full": 60
            },
            "style_color": "DR9747-025",
            "subtitle": "Baby/Toddler Shoes",
            "title": "Jordan 1 Low Alt",
            "url": "https://www.nike.com/t/jordan-1-low-alt-baby-toddler-shoes-w9HO9jOz/DR9747-025"
          }
        ]
      }
    ]
  },
  "genders": [
    "MEN"
  ],
  "global_pid": "1015957780",
  "group_key": "w9HO9jOz",
  "images": [
    "https://secure-images.nike.com/is/image/DotCom/IV6045_451"
  ],
  "language": "en",
  "merch_product_id": "d2599a51-096f-5cf7-b207-5be9cdf2165b",
  "observed_at_ms": 1757300000000,
  "price": {
    "currency": "USD",
    "current": 120,
    "discounted": false,
    "full": 120
  },
  "product_type": "FOOTWEAR",
  "purchase_limit": 10,
  "size_chart_url": "https://www.nike.com/size-fit/mens-footwear",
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
  "specifications": "",
  "style_code": "IV6045",
  "style_color": "IV6045-451",
  "subtitle": "Men's Shoes",
  "title": "Air Jordan 1 Low",
  "url": "https://www.nike.com/t/air-jordan-1-low-mens-shoes-w9HO9jOz/IV6045-451"
}
```

### Notes

- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/product.json`](../../../catalog/models/nike/product.json) · Store page: https://www.sandbase.ai/model/nike/product
