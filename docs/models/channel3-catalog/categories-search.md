# Channel3 Categories Search API (channel3-catalog/categories-search): pricing, parameters and code examples

`channel3-catalog/categories-search` · data API · Channel3 · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/channel3.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=channel3-catalog%2Fcategories-search#inspect)

**Price:** variable (reference: $0.002) · **Modes:** sync

Use to turn words into the category slug the product filters take.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=channel3-catalog%2Fcategories-search#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=channel3-catalog%2Fcategories-search#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "channel3-catalog/categories-search", "query": "sofas"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('channel3-catalog/categories-search', {'query': 'sofas'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("channel3-catalog/categories-search", {
  "query": "sofas"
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
	result, err := c.Run(ctx, "channel3-catalog/categories-search", sandbase.Params{
		"query": "sofas",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/channel3-catalog/categories-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Results to return, 1 to 20. Default 5.  |
| `query` | string | yes | Category words, such as sofas or yoga mats.  |

## Details

This API searches product categories by keyword and returns matching categories ordered with the closest match first. It requires a text query string and accepts an optional limit parameter to specify how many results to return.

### Use cases

- Convert user search keywords into category slugs for downstream product queries.
- Populate category suggestion or autocomplete dropdowns in an e-commerce search interface.
- Retrieve breadcrumb path hierarchies for relevant catalog categories.
- Check whether a matched category contains deeper child categories before displaying sub-filters.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/channel3-catalog/categories-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "sofas"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query` | string | Yes | Category words, such as sofas or yoga mats. |
| `limit` | number | No | Results to return, 1 to 20. Default 5. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "has_children": true,
      "path": [
        {
          "slug": "furniture",
          "title": "Furniture"
        }
      ],
      "slug": "sofas",
      "title": "Sofas"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `categories[]` | List of category objects matching the query terms, ordered from best match to worst. |
| `categories[].has_children` | Boolean flag indicating whether the category contains nested subcategories. |
| `categories[].path[]` | Ordered array of ancestor categories representing the full hierarchy from top level to the current category. |
| `categories[].path[].slug` | URL-safe identifier string for a specific level in the category hierarchy. |
| `categories[].path[].title` | Human-readable name for a specific level in the category hierarchy. |
| `categories[].slug` | URL-safe identifier string for the matched category, used as a filter value in product searches. |
| `categories[].title` | Human-readable display name of the matched category. |

### Notes

- The `limit` parameter accepts integers between 1 and 20, defaulting to 5 if omitted.
- Category slugs from `categories[].slug` can be passed as filter inputs to [channel3-catalog/products-search](products-search.md) and [channel3-catalog/products-browse](products-browse.md).
- Each entry in `categories[].path[]` starts at the root category and terminates at the current matched category.
- Data comes from Channel3 and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/channel3-catalog/categories-search.json`](../../../catalog/models/channel3-catalog/categories-search.json) · Store page: https://www.sandbase.ai/model/channel3-catalog/categories-search
