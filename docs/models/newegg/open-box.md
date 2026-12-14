# Newegg Open Box API: pricing, parameters and code examples

`newegg/open-box` · data API · Newegg · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Open-box availability on Newegg US for a model number or product keywords: the retailer's Open Box facet, only listings flagged open-box, each with price, in-stock flag and seller.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "newegg/open-box", "query": "rtx 5070"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('newegg/open-box', {'query': 'rtx 5070'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("newegg/open-box", {
  "query": "rtx 5070"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "newegg/open-box", sandbase.Params{
	"query": "rtx 5070",
})
```

Same call via the path form: `POST /v1/api/newegg/open-box` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `query` | string | yes | Model number or product keywords, e.g. rtx 5070 or QN65S90D.  |
| `in_stock_only` | boolean |  | In stock only.  |

## Details

This API retrieves open-box listings from Newegg US for a specified search query or model number. It requires a text query and supports optional parameters to paginate results and filter exclusively for in-stock items. Returned data includes current item pricing, stock status, product identifiers, and seller information.

### Use cases

- Tracking discounted open-box inventory for high-demand computer components and electronics.
- Alerting users when an open-box unit for a specific hardware model number becomes available.
- Verifying whether open-box inventory is sold directly by Newegg or by third-party marketplace merchants.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/newegg/open-box" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "rtx 5070"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `in_stock_only` | boolean | No | In stock only. |
| `page` | number | No | Page. |
| `query` | string | Yes | Model number or product keywords, e.g. rtx 5070 or QN65S90D. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "condition": "open_box",
  "count": 2,
  "has_more": false,
  "in_stock_only": false,
  "next_page": null,
  "observed_at_ms": 1797167846455,
  "page": 1,
  "query": "rtx 5070",
  "results": [
    {
      "brand": "GIGABYTE",
      "buying_options_count": 1,
      "condition": {
        "is_new": false,
        "is_open_box": true,
        "is_refurbished": false,
        "label": "open_box"
      },
      "image_url": null,
      "in_stock": true,
      "is_sponsored": false,
      "item_number": "14-932-767R",
      "model_number": "GV-N507TAERO OC-16GD",
      "price": {
        "currency": "USD",
        "current": 1399.99,
        "final_with_shipping": 1399.99,
        "free_shipping": true,
        "instant_savings": 0,
        "list": 1399.99,
        "map": null,
        "shipping_charge": 0
      },
      "promotion": null,
      "rating": {
        "average": 0,
        "count": 0
      },
      "retailer": "newegg",
      "seller": {
        "name": "Newegg",
        "rating": null,
        "review_count": null,
        "sold_by_retailer": true
      },
      "ships_from": "United States",
      "title": "GIGABYTE AERO GeForce RTX 5070 Ti Graphics Card GV-N507TAERO OC-16GD",
      "url": "https://www.newegg.com/gigabyte-gv-n507taero-oc-16gd-geforce-rtx-5070-ti-16gb-graphics-card-triple-fans/p/N82E16814932767R"
    }
  ],
  "retailer": "newegg",
  "source_url": "https://www.newegg.com/p/pl?d=rtx+5070&N=4809",
  "total_item_count": 2
}
```

### Response fields

| Field | Meaning |
|---|---|
| `results[].item_number` | Unique inventory item identifier assigned by Newegg. |
| `results[].model_number` | Manufacturer model number for the product. |
| `results[].in_stock` | Boolean indicating whether the open-box unit is currently available to purchase. |
| `results[].seller.sold_by_retailer` | Boolean indicating whether the listing is sold directly by Newegg rather than a third-party seller. |
| `results[].condition.is_open_box` | Boolean confirming the product is listed under Newegg's open-box condition tier. |
| `has_more` | Boolean indicating if additional pages of open-box results are available. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the listing data was recorded. |

### Notes

- An empty results array indicates that there are currently no open-box units listed on Newegg matching the query.
- Pagination is controlled using the page parameter, with next_page providing the subsequent page index when has_more is true.
- Set in_stock_only to true to filter out open-box items that are out of stock.
- To query standard retail inventory across all conditions, use [newegg/search](/apis/newegg/search), or retrieve item details by ID with [newegg/product](/apis/newegg/product).
- Data comes from Newegg and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/newegg/open-box.json`](../../../catalog/models/newegg/open-box.json) · Store page: https://www.sandbase.ai/model/newegg/open-box
