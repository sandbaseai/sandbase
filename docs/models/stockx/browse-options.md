# StockX Browse Options API: pricing, parameters and code examples

`stockx/browse-options` · data API · StockX · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Look up valid sort ids and brand aliases before calling search_products or browse_products.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "stockx/browse-options"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('stockx/browse-options', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("stockx/browse-options", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "stockx/browse-options", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/stockx/browse-options` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `country` | string |  | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified.  |

## Details

The sort ids StockX accepts for browse/search and the site's top and trending brand aliases.

### When to use

Look up valid sort ids and brand aliases before calling search_products or browse_products.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/stockx/browse-options" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | StockX market: US (prices in USD) or GB (prices in GBP). Other markets exist upstream but were not verified. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "observed_at_ms": 1791621760288,
  "sorts": [
    {
      "id": "featured",
      "name": "Featured",
      "order": "DESC",
      "seo_url_key": "featured-desc"
    }
  ],
  "top_brands": [
    {
      "alias": "nike",
      "name": "Nike"
    }
  ],
  "trending_brands": [
    {
      "alias": "supreme",
      "name": "Supreme"
    }
  ]
}
```

### Notes

- Data comes from StockX through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/stockx/browse-options.json`](../../../catalog/models/stockx/browse-options.json) · Store page: https://www.sandbase.ai/model/stockx/browse-options
