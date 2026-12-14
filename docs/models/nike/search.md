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

Search or browse Nike US products, preserving color groups, facets, and one page of results.

### When to use

Search Nike US products with query or browse path. For the first page, provide query or path and optionally count (24, 50 or 100; default 24). For the next page, return next_cursor as cursor without query, path or count. Use product for one known style.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "canonical_url": "https://www.nike.com/w",
  "country": "US",
  "facets": [
    {
      "id": "6de391eb-ab3d-4625-a5e7-d537e87f2bfa",
      "label": "Sports",
      "options": [
        {
          "id": "193af413-39b0-4d7e-ae34-558821381d3f",
          "label": "Lifestyle",
          "path": "/w/lifestyle-13jrm",
          "result_count": 1473,
          "selected": false
        }
      ]
    }
  ],
  "group_count": 2,
  "groups": [
    {
      "card_type": "default",
      "variants": [
        {
          "attributes": [
            "PROMOS_EXCLUDED"
          ],
          "badge": "Just In",
          "color": "Black/Light Graphite/White",
          "global_product_id": "73968531-13c5-476d-93a2-b531475220d3",
          "group_key": "w8gbGIiw",
          "images": {
            "portrait": "https://static.nike.com/a/images/t_default/u_126ab356-44d8-4a06-89b4-fcdcc8df0245,c_scale,fl_relative,w_1.0,h_1.0,fl_layer_apply/8376dc9b-9370-4624-858d-017b...",
            "square": "https://static.nike.com/a/images/t_default/u_126ab356-44d8-4a06-89b4-fcdcc8df0245,c_scale,fl_relative,w_1.0,h_1.0,fl_layer_apply/12304076-43a9-40e3-b65c-7b15..."
          },
          "merch_product_id": "b146f846-19f0-5f5b-b34e-10e7f58f7470",
          "price": {
            "currency": "USD",
            "current": 215,
            "discount_percent": 0,
            "full": 215
          },
          "product_type": "FOOTWEAR",
          "style_color": "305381-007",
          "subtitle": "Men's Shoes",
          "title": "Air Jordan 8 Retro \"Chrome\"",
          "url": "https://www.nike.com/t/air-jordan-8-retro-chrome-mens-shoes-w8gbGIiw/305381-007"
        }
      ]
    }
  ],
  "language": "en",
  "next_cursor": "/discover/product_wall/v1/marketplace/US/language/en/consumerChannelId/d9a5bc42-4b9c-4976-858a-f159cf99c647?path=/w&searchTerms=jordans&queryType=PRODUCTS&an...",
  "observed_at_ms": 1757300000000,
  "query": "jordans",
  "title": null,
  "total_pages": 78,
  "total_resources": 1862,
  "variant_count": 7
}
```

### Notes

- Data comes from Nike and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/nike/search.json`](../../../catalog/models/nike/search.json) · Store page: https://www.sandbase.ai/model/nike/search
