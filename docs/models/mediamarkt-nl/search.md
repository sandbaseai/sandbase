# MediaMarkt Netherlands Product Search API: pricing, parameters and code examples

`mediamarkt-nl/search` · data API · MediaMarkt Netherlands · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/mediamarkt-netherlands.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=mediamarkt-nl%2Fsearch#inspect)

**Price:** variable (reference: $0.01) · **Modes:** sync

Finding Dutch MediaMarkt products, prices and availability by keyword, or looking one product up by EAN/GTIN (exact hit or empty page); pass `product_id` from an item to `product` for specs.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=mediamarkt-nl%2Fsearch#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=mediamarkt-nl%2Fsearch#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "mediamarkt-nl/search", "query": "staubsauger"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('mediamarkt-nl/search', {'query': 'staubsauger'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("mediamarkt-nl/search", {
  "query": "staubsauger"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "mediamarkt-nl/search", sandbase.Params{
		"query": "staubsauger",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/mediamarkt-nl/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page of 12 products; pass the previous `next_page`.  |
| `query` | string | yes | Search text (Dutch or English product names, brands, model numbers) or an EAN/GTIN barcode (digits only, e.g. `4548736142428`; a 12-digit UPC-A or 14-digit GTIN-14 is looked up in the 13-digit form the site indexes),…  |

## Details

This API searches mediamarkt.nl by keyword or barcode, returning pages of up to 12 products with EUR pricing, stock availability, ratings, and product identifiers. It requires a search query string and accepts an optional 1-based page number. Barcode inputs perform an exact match lookup, while text queries support category redirects and automated query fallbacks.

### Use cases

- Looking up current product pricing and delivery lead times on mediamarkt.nl using a 13-digit EAN.
- Tracking search placement and competitor availability across specific brand or category keywords in the Netherlands.
- Identifying whether listings are fulfilled directly by MediaMarkt or sold by third-party marketplace sellers.
- Collecting product IDs from search results to fetch detailed specifications from downstream endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/mediamarkt-nl/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "4548736142428"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | 1-based page of 12 products; pass the previous `next_page`. |
| `query` | string | Yes | Search text (Dutch or English product names, brands, model numbers) or an EAN/GTIN barcode (digits only, e.g. `4548736142428`; a 12-digit UPC-A or 14-digit GTIN-14 is looked up in the 13-digit form the site indexes), which the site resolves to exactly one product or none. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category": null,
  "count": 1,
  "country": "NL",
  "currency": "EUR",
  "has_more": false,
  "items": [
    {
      "badges": [
        "Gratis Storytel Unlimited + winactie"
      ],
      "brand": "SONY",
      "category_path": [
        {
          "id": "CAT_NL_MM_1815",
          "name": "Audio"
        }
      ],
      "delivery": {
        "available": true,
        "display_status": "AVAILABLE",
        "earliest": "2026-12-29T07:00:00.000Z",
        "latest": "2026-12-29T19:00:00.000Z",
        "status": "AVAILABLE_ON_NEXT_DAY"
      },
      "ean": "4548736142428",
      "image": "https://assets.mmsrg.com/isr/166325/c1/-/ASSET_MMS_102476726",
      "marketplace_seller": null,
      "name": "SONY WH-CH720N Over-ear Bedrade hoofdtelefoon Met Noise-cancelling Zwart",
      "online_status": "AVAILABLE",
      "pickup": {
        "available": true,
        "display_status": "PARTIALLY_AVAILABLE",
        "status": "NO_STORE_SELECTED"
      },
      "price": 67.99,
      "product_id": "1751313",
      "rating": {
        "count": 972,
        "scale": 5,
        "score": 4.57
      },
      "strike_price": null,
      "strike_price_type": null,
      "url": "https://www.mediamarkt.nl/nl/product/_sony-wh-ch720n-hoofdtelefoon-zwart-1751313.html"
    }
  ],
  "matched_query": "4548736142428",
  "next_page": null,
  "observed_at_ms": 1798474367908,
  "page": 1,
  "page_size": 12,
  "pages": 1,
  "query": "4548736142428",
  "result_type": "search",
  "total": 1
}
```

### Response fields

| Field | Meaning |
|---|---|
| `items[].product_id` | The internal MediaMarkt article identifier string used for individual product lookups. |
| `items[].ean` | The product's standard 13-digit European Article Number. |
| `items[].price` | Current selling price in EUR as a floating-point number. |
| `items[].delivery.available` | Boolean indicating whether the product is currently in stock for postal or courier delivery. |
| `items[].pickup.status` | Inventory status string indicating store collection availability across retail locations. |
| `items[].rating.score` | Average customer review score, evaluated out of the scale specified in rating.scale. |
| `result_type` | Classification of the response matching strategy, such as search, category_redirect, or fallback. |
| `matched_query` | The normalized 13-digit barcode or rewritten search string executed by the catalog search engine. |

### Notes

- Barcode queries must contain digits only; 12-digit UPC-A and 14-digit GTIN-14 inputs are normalized to 13 digits, reflected in matched_query.
- When a specific model number has no direct match, the site populates the result set with related products without an error status; verify matches against items[].name or items[].ean.
- Results paginate in increments of 12 items up to a maximum of 30 pages using the page parameter.
- Pass items[].product_id to [mediamarkt-nl/product](product.md) to retrieve full technical specifications.
- Data comes from MediaMarkt Netherlands and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/mediamarkt-nl/search.json`](../../../catalog/models/mediamarkt-nl/search.json) · Store page: https://www.sandbase.ai/model/mediamarkt-nl/search
