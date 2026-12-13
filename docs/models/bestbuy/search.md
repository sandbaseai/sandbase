# Best Buy Search API: pricing, parameters and code examples

`bestbuy/search` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Fetch one search page.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/search", "query": "iphone 16"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/search', {'query': 'iphone 16'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/search", {
  "query": "iphone 16"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/search", sandbase.Params{
	"query": "iphone 16",
})
```

Same call via the path form: `POST /v1/api/bestbuy/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page.  |
| `query` | string | yes | Query.  |

## Details

Fetch one search page. Next-page input is returned; blocked pages raise an error.

### When to use

Fetch one search page. Next-page input is returned; blocked pages raise an error.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "iphone 16"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `page` | number | No | Page. |
| `query` | string | Yes | Query. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "count": 16,
  "country": "US",
  "has_more": true,
  "next_page": 2,
  "observed_at_ms": 1791240304561,
  "page": 1,
  "query": "iphone 16",
  "results": [
    {
      "brand": "Apple",
      "image_url": "https://pisces.bbystatic.com/image2/BestBuy_US/images/products/20da9f11-6aaa-4740-9f6c-32c8c6c4b5f8.jpg",
      "price": {
        "currency": "USD",
        "current": 519.99,
        "regular": 599.99,
        "restricted_message": null
      },
      "rating": 4.7,
      "review_count": 669,
      "sku": "6507524",
      "title": "Apple - iPhone 16e 128GB - Apple Intelligence (Unlocked) - White",
      "url": "https://www.bestbuy.com/product/apple-iphone-16e-128gb-apple-intelligence-unlocked-white/JJGCQG2GTF"
    }
  ],
  "unavailable_skus": []
}
```

### Notes

- Data comes from Best Buy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/search.json`](../../../catalog/models/bestbuy/search.json) · Store page: https://www.sandbase.ai/model/bestbuy/search
