# Newegg Search API: pricing, parameters and code examples

`newegg/search` · data API · Newegg · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search Newegg US by model number, SKU-like keyword or product name.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "newegg/search", "query": "rtx 5070"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('newegg/search', {'query': 'rtx 5070'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("newegg/search", {
  "query": "rtx 5070"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "newegg/search", sandbase.Params{
	"query": "rtx 5070",
})
```

Same call via the path form: `POST /v1/api/newegg/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `query` | string | yes | Model number, part number or product keywords, e.g. GV-N507TWF3OC-16GD or Sony WH-1000XM5.  |
| `condition` | string |  | Condition facet applied upstream.  |
| `in_stock_only` | boolean |  | Apply the retailer's In Stock facet.  |

## Details

The Newegg Search API retrieves product search results from Newegg US, including pricing, availability, condition, ratings, and seller details. It requires a search query such as a product name, model number, or SKU keyword, and supports optional filtering by condition and stock availability.

### Use cases

- Monitor competitive pricing and shipping charges across specific GPU or hardware models.
- Track real-time in-stock status for fast-selling PC components and electronics.
- Identify marketplace sellers versus direct Newegg retail listings for specific product lines.
- Discover product URLs and internal item numbers to feed into downstream product detail scrapers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/newegg/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "rtx 5070"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `condition` | string | No | Condition facet applied upstream. |
| `in_stock_only` | boolean | No | Apply the retailer's In Stock facet. |
| `page` | number | No | Page. |
| `query` | string | Yes | Model number, part number or product keywords, e.g. GV-N507TWF3OC-16GD or Sony WH-1000XM5. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "condition": "any",
  "count": 37,
  "has_more": true,
  "in_stock_only": false,
  "next_page": 2,
  "observed_at_ms": 1797167846484,
  "page": 1,
  "query": "rtx 5070",
  "results": [
    {
      "brand": "MSI",
      "buying_options_count": 74,
      "condition": {
        "is_new": false,
        "is_open_box": false,
        "is_refurbished": false,
        "label": "unknown"
      },
      "image_url": null,
      "in_stock": true,
      "is_sponsored": false,
      "item_number": "14-137-931",
      "model_number": "RTX 5070 TI 16G GAMING TRIO OC",
      "price": {
        "currency": "USD",
        "current": 1499.99,
        "final_with_shipping": 1499.99,
        "free_shipping": true,
        "instant_savings": 132.5,
        "list": 1632.49,
        "map": null,
        "shipping_charge": 0
      },
      "promotion": null,
      "rating": {
        "average": 4.6,
        "count": 413
      },
      "retailer": "newegg",
      "seller": {
        "name": "Newegg",
        "rating": null,
        "review_count": null,
        "sold_by_retailer": true
      },
      "ships_from": "United States",
      "title": "MSI Gaming GeForce RTX 5070 Ti Graphics Card RTX 5070 Ti 16G GAMING TRIO OC",
      "url": "https://www.newegg.com/msi-rtx-5070-ti-16g-gaming-trio-oc-geforce-rtx-5070-ti-16gb-graphics-card-triple-fans/p/N82E16814137931"
    }
  ],
  "retailer": "newegg",
  "source_url": "https://www.newegg.com/p/pl?d=rtx+5070",
  "total_item_count": 2885
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of product results returned on the current page. |
| `has_more` | A boolean indicating whether additional result pages exist for the current query. |
| `next_page` | The page number to request next to continue iterating through results. |
| `results[].item_number` | Newegg's internal product identifier formatted as a hyphenated code. |
| `results[].model_number` | The manufacturer part or model number for the product. |
| `results[].in_stock` | A boolean flag indicating if the listing is currently available to purchase. |
| `results[].seller.sold_by_retailer` | A boolean indicating whether the item is sold directly by Newegg rather than a third-party marketplace seller. |
| `total_item_count` | The estimated total number of matching listings across all pages for the query. |

### Notes

- Pagination is driven by incrementing the page parameter, guided by next_page and has_more in the response.
- Results can be narrowed upstream by passing in_stock_only as true or specifying a condition filter.
- Individual items identified by item_number or url can be queried directly via [newegg/product](/apis/newegg/product) for full listing specifications, or [newegg/reviews](/apis/newegg/reviews) for customer feedback.
- Data comes from Newegg and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/newegg/search.json`](../../../catalog/models/newegg/search.json) · Store page: https://www.sandbase.ai/model/newegg/search
