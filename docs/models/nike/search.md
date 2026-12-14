# Nike Search API: pricing, parameters and code examples

`nike/search` · data API · Nike · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search Nike US products with query or browse path.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Returns Nike US product catalog listings matching a search keyword or browse category path. The endpoint yields grouped product models with variant colorways, prices, image links, and category facets. An initial request requires either a search query or a browse path, while subsequent pages require an opaque cursor.

### Use cases

- Populate a footwear search directory using keyword queries like 'shoes' or 'jordans'.
- Display available catalog filters and category counts using the returned facets array.
- Present product model listings alongside all available colorway variations and image assets.
- Track active retail and discounted pricing across current Nike US inventory.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/nike/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "shoes"}'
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
  "canonical_url": "https://www.nike.com/w",
  "country": "US",
  "facets": [
    {
      "id": "527f2d29-89bd-422d-a53a-cdb52784a8a9",
      "label": "Gender",
      "options": [
        {
          "id": "0f64ecc7-d624-4e91-b171-b83a03dd8550",
          "label": "Men",
          "path": "/w/mens-nik1",
          "result_count": 819,
          "selected": false
        }
      ]
    }
  ],
  "group_count": 24,
  "groups": [
    {
      "card_type": "default",
      "variants": [
        {
          "attributes": [
            "BEST_SELLER"
          ],
          "badge": "Best Seller",
          "color": "White/White",
          "global_product_id": "fecf1975-b4ba-307c-8747-8aa654924118",
          "group_key": "DZejrQoC",
          "images": {
            "portrait": "https://static.nike.com/a/images/t_default/u_9ddf04c7-2a9a-4d76-add1-d15af8f0263d,c_scale,fl_relative,w_1.0,h_1.0,fl_layer_apply/b7d9211c-26e7-431a-ac24-b054...",
            "square": "https://static.nike.com/a/images/t_default/u_9ddf04c7-2a9a-4d76-add1-d15af8f0263d,c_scale,fl_relative,w_1.0,h_1.0,fl_layer_apply/e6da41fa-1be4-4ce5-b89c-22be..."
          },
          "merch_product_id": "30694dee-8fb4-5e23-a8be-02dc261bc7b0",
          "price": {
            "currency": "USD",
            "current": 115,
            "discount_percent": 0,
            "full": 115
          },
          "product_type": "FOOTWEAR",
          "style_color": "CW2288-111",
          "subtitle": "Men's Shoes",
          "title": "Nike Air Force 1 '07",
          "url": "https://www.nike.com/t/air-force-1-07-mens-shoes-DZejrQoC/CW2288-111"
        }
      ]
    }
  ],
  "language": "en",
  "next_cursor": "/discover/product_wall/v1/marketplace/US/language/en/consumerChannelId/d9a5bc42-4b9c-4976-858a-f159cf99c647?path=/w&searchTerms=shoes&queryType=PRODUCTS&anch...",
  "observed_at_ms": 1797262609813,
  "query": "shoes",
  "title": null,
  "total_pages": 71,
  "total_resources": 1697,
  "variant_count": 298
}
```

### Response fields

| Field | Meaning |
|---|---|
| `group_count` | The total number of product groups returned in the current response page. |
| `facets[].label` | The display name of the filter category, such as Gender or Kids. |
| `facets[].options[].result_count` | The number of matching items available if that specific filter path is applied. |
| `groups[].variants[].global_product_id` | The unique UUID assigned to the specific product variant. |
| `groups[].variants[].style_color` | The Nike style and color code identifier for the item (e.g., CW2288-111). |
| `groups[].variants[].title` | The primary product model name, such as Nike Air Force 1 '07. |
| `groups[].variants[].price.current` | The current selling price of the item variant in the currency specified. |
| `groups[].variants[].price.discount_percent` | The percentage markdown applied to the product, where 0 indicates full price. |
| `groups[].variants[].images.portrait` | Direct URL to the vertical orientation product photograph. |

### Notes

- First-page requests accept a query string or a path formatted as ^/w(?:/[A-Za-z0-9-]+)*$, with count options restricted to 24, 50, or 100 (defaults to 24).
- To retrieve subsequent pages, pass next_cursor into cursor while omitting query, path, and count parameters.
- To retrieve complete details for a single item discovered via style_color, query the [nike/product](/apis/nike/product) API.
- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/search.json`](../../../catalog/models/nike/search.json) · Store page: https://www.sandbase.ai/model/nike/search
