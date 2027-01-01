# Channel3 Brands Search API (channel3-catalog/brands-search): pricing, parameters and code examples

`channel3-catalog/brands-search` · data API · Channel3 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/channel3.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fbrands-search#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Use to turn a brand name into the Channel3 brand id the product filters take.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=channel3-catalog%2Fbrands-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=channel3-catalog%2Fbrands-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "channel3-catalog/brands-search", "query": "Nike"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('channel3-catalog/brands-search', {'query': 'Nike'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("channel3-catalog/brands-search", {
  "query": "Nike"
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
	result, err := c.Run(ctx, "channel3-catalog/brands-search", sandbase.Params{
		"query": "Nike",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/channel3-catalog/brands-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Results to return, 1 to 20. Default 5.  |
| `query` | string | yes | Brand name, such as Nike or lululemon.  |
| `country` | string |  | ISO 3166-1 alpha-2 country, such as US or GB. Default US.  |
| `category_ids` | array |  | Category slugs (from categories/search) to restrict to. An unknown slug is refused.  |

## Details

This API searches the Channel3 brand catalog by name and returns ranked matching brand records. It requires a text query string and optionally accepts a result limit, an ISO 3166-1 alpha-2 country code, and category slugs to restrict results. It is primarily used to resolve arbitrary brand names into Channel3 brand identifiers.

### Use cases

- Resolving user-entered brand strings into standardized brand IDs for filtering product catalog searches.
- Powering autocomplete suggestions in search boxes when users type brand names.
- Retrieving brand logo image URLs and short descriptions for brand directory pages.
- Restricting brand lookups to specific product niches by passing category slugs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/channel3-catalog/brands-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "Nike"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Brand name, such as Nike or lululemon. |
| `limit` | number | No | Results to return, 1 to 20. Default 5. |
| `category_ids` | array<string> | No | Category slugs (from categories/search) to restrict to. An unknown slug is refused. |
| `country` | string | No | ISO 3166-1 alpha-2 country, such as US or GB. Default US. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "brands": [
    {
      "description": "Nike offers a wide variety of athletic apparel, clothing, and equipment.\n",
      "id": "MpZS",
      "logo_url": "https://cdn.trychannel3.com/logo-brand-MpZS",
      "name": "Nike"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `brands[]` | List of brand objects matching the query, ordered with the closest match first. |
| `brands[].id` | Unique string identifier for the brand in Channel3. |
| `brands[].name` | Official display name of the brand. |
| `brands[].description` | Plain text summary describing the brand and the types of products it sells. |
| `brands[].logo_url` | HTTPS URL pointing to an image file of the brand's logo. |

### Notes

- The limit parameter controls the number of returned brands and must be an integer between 1 and 20, defaulting to 5.
- The country parameter defaults to US and must be provided as a two-letter ISO 3166-1 alpha-2 code.
- Category filters must use valid slugs obtained from [channel3-catalog/categories-search](categories-search.md); any unrecognized slug causes the request to fail.
- Returned brands[].id values can be passed directly as brand filter parameters in [channel3-catalog/products-search](products-search.md).
- Data comes from Channel3 and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/channel3-catalog/brands-search.json`](../../../catalog/models/channel3-catalog/brands-search.json) · Store page: https://www.sandbase.ai/model/channel3-catalog/brands-search
