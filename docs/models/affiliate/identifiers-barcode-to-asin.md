# Affiliate.com Identifiers Barcode to ASIN API: pricing, parameters and code examples

`affiliate/identifiers-barcode-to-asin` · data API · Affiliate.com · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/affiliate-com.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=affiliate%2Fidentifiers-barcode-to-asin#inspect)

**Price:** variable (reference: $0.05) · **Modes:** sync

Find the Amazon ASINs, and the marketplaces they are listed in, for a product barcode.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=affiliate%2Fidentifiers-barcode-to-asin#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=affiliate%2Fidentifiers-barcode-to-asin#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "affiliate/identifiers-barcode-to-asin", "barcodes": ["96385074"]}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('affiliate/identifiers-barcode-to-asin', {'barcodes': ['96385074']})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("affiliate/identifiers-barcode-to-asin", {
  "barcodes": [
    "96385074"
  ]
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
	result, err := c.Run(ctx, "affiliate/identifiers-barcode-to-asin", sandbase.Params{
		"barcodes": []any{"96385074"},
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/affiliate/identifiers-barcode-to-asin` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `barcodes` | array | yes | Numeric UPC/EAN/GTIN barcodes, 1 to 10 per call.  |

## Details

This API converts product barcodes into corresponding Amazon ASINs and their marketplace locales. It accepts an array of 1 to 10 UPC, EAN, or GTIN strings and returns a map of matches grouped by barcode. Barcodes with no corresponding ASIN are excluded from the output.

### Use cases

- Identify corresponding Amazon product catalog listings using UPC or EAN codes from warehouse inventory.
- Determine which regional Amazon marketplaces list a specific product barcode.
- Map barcode catalogs against Amazon listings for cross-platform price monitoring.
- Convert merchant feed barcodes into Amazon ASINs to construct localized affiliate product links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/affiliate/identifiers-barcode-to-asin" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"barcodes": ["8806095074122", "0887276760049"]}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `barcodes` | array<string> | Yes | Numeric UPC/EAN/GTIN barcodes, 1 to 10 per call. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "0887276760049": [
      {
        "asin": "B0C792QRW6",
        "locale": "de"
      }
    ],
    "8806095074122": [
      {
        "asin": "B0C792QRW6",
        "locale": "us"
      }
    ]
  },
  "meta": {
    "from": "barcode",
    "from_total": 2,
    "to": "asin",
    "to_total": 2
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data` | An object containing matched barcode strings as keys and their corresponding Amazon listing arrays as values. |
| `data.0887276760049[]` | An array of Amazon listings matched to the requested barcode. |
| `data.0887276760049[].asin` | The 10-character Amazon Standard Identification Number assigned to the product. |
| `data.0887276760049[].locale` | The two-letter country code representing the Amazon marketplace domain (such as de, uk, or us). |
| `meta.from` | The input identifier type processed in the request, represented as a string. |
| `meta.from_total` | The total number of barcode identifiers submitted in the request. |
| `meta.to` | The target identifier type produced by the lookup, represented as a string. |
| `meta.to_total` | The number of input barcodes that successfully mapped to at least one target identifier. |

### Notes

- The request body requires a `barcodes` array containing between 1 and 10 numeric barcode strings.
- Unmatched barcodes are omitted from `data`, meaning `data` will be an empty object `{}` if none of the submitted barcodes match an ASIN.
- To perform the reverse mapping from Amazon product IDs to barcodes, use [affiliate/identifiers-asin-to-barcode](identifiers-asin-to-barcode.md).
- Data comes from Affiliate.com and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/affiliate/identifiers-barcode-to-asin.json`](../../../catalog/models/affiliate/identifiers-barcode-to-asin.json) · Store page: https://www.sandbase.ai/model/affiliate/identifiers-barcode-to-asin
