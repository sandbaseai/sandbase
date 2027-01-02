# UPCitemdb Barcode Product Details API: pricing, parameters and code examples

`upcitemdb/lookup-upc` · data API · UPCitemdb · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/upcitemdb.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=upcitemdb%2Flookup-upc#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Resolving a UPC/EAN/GTIN barcode to product title, brand, category, specifications, and retailer offers.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=upcitemdb%2Flookup-upc#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=upcitemdb%2Flookup-upc#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upcitemdb/lookup-upc", "upc": "96385074"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upcitemdb/lookup-upc', {'upc': '96385074'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("upcitemdb/lookup-upc", {
  "upc": "96385074"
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
	result, err := c.Run(ctx, "upcitemdb/lookup-upc", sandbase.Params{
		"upc": "96385074",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/upcitemdb/lookup-upc` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `upc` | string | yes | 8 to 14 digit UPC, EAN, or GTIN barcode (hyphens and spaces ignored).  |

## Details

This API accepts an 8 to 14 digit barcode string (UPC, EAN, or GTIN) and returns matched product metadata. The response includes core product details such as title, brand, category taxonomy, images, historical price ranges, and active merchant offers.

### Use cases

- Autofilling product titles, brands, and imagery into an inventory catalog after scanning a barcode.
- Comparing retailer listing prices and checking historical high and low prices for a specific item.
- Converting 12-digit UPC codes to standard 13-digit EAN identifiers.
- Enriching e-commerce transaction logs with standardized product category hierarchies.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upcitemdb/lookup-upc" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"upc": "012993441012"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `upc` | string | Yes | 8 to 14 digit UPC, EAN, or GTIN barcode (hyphens and spaces ignored). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "item": {
    "asin": null,
    "brand": "LaCroix",
    "category": "Food, Beverages & Tobacco > Beverages > Water > Carbonated Water",
    "color": null,
    "description": "Passionfruit now available nationwide! Check your local retailers as our newest flavor is added to store shelves throughout early 2015 Gender: unisex.",
    "dimension": null,
    "ean": "0012993441012",
    "highest_recorded_price": 15.92,
    "images": [
      "https://target.scene7.com/is/image/Target/GUEST_ef534a5d-9877-422b-a0aa-5be041e771db?wid=1000&hei=1000"
    ],
    "lowest_recorded_price": 0.89,
    "model": "52782585",
    "offers": [
      {
        "availability": null,
        "condition": "New",
        "currency": null,
        "domain": "target.com",
        "link": "https://www.upcitemdb.com/norob/alink/?id=x2s263w2y223f474u2&tid=1&seq=1798474081&plt=1c5418df7affe78c176bde1d144b5f86",
        "merchant": "Target",
        "price": 0.89,
        "title": "LaCroix Enhanced Sparkling Water Passionfruit - 12 fl oz",
        "updated_t": 1600745977
      }
    ],
    "size": null,
    "title": "LaCroix Enhanced Sparkling Water Passionfruit - 12 fl oz",
    "upc": "012993441012",
    "weight": null
  },
  "query_upc": "012993441012",
  "url": "https://api.upcitemdb.com/prod/trial/lookup?upc=012993441012"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `item.title` | Full product title and packaging description. |
| `item.brand` | Manufacturer or brand name associated with the product. |
| `item.category` | Taxonomy path for the product, with category tiers separated by ' > '. |
| `item.ean` | Thirteen-digit European Article Number (EAN) string representation of the barcode. |
| `item.lowest_recorded_price` | Lowest recorded historical price for the product as a numeric float. |
| `item.highest_recorded_price` | Highest recorded historical price for the product as a numeric float. |
| `item.images[]` | Publicly accessible URLs for product images. |
| `item.offers[].merchant` | Name of the retailer or merchant listing the product offer. |
| `item.offers[].price` | Retail offer price listed by the merchant as a float. |
| `item.offers[].updated_t` | Unix timestamp in seconds indicating when the merchant offer was last recorded. |

### Notes

- The `upc` parameter accepts 8 to 14 digit numeric strings; spaces and hyphens are ignored.
- Attributes such as `asin`, `color`, `dimension`, `size`, and `weight` return `null` when no data is available for the item.
- To find products using keywords or brand names instead of a barcode, use [upcitemdb/search-products](search-products.md).
- Data comes from UPCitemdb and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upcitemdb/lookup-upc.json`](../../../catalog/models/upcitemdb/lookup-upc.json) · Store page: https://www.sandbase.ai/model/upcitemdb/lookup-upc
