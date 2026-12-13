# Alibaba B2b Price Tiers API: pricing, parameters and code examples

`alibaba/b2b-price-tiers` · data API · Alibaba · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read advertised unit prices in USD from source dollarPrice fields: quantity tiers when the product publishes a ladder, otherwise one record per SKU (colour or other variant, labeled in variant and sku_id) at the…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba/b2b-price-tiers", "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('alibaba/b2b-price-tiers', {'url': 'https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("alibaba/b2b-price-tiers", {
  "url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "alibaba/b2b-price-tiers", sandbase.Params{
	"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html",
})
```

Same call via the path form: `POST /v1/api/alibaba/b2b-price-tiers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string | yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$.  |

## Details

Read advertised unit prices in USD from source dollarPrice fields: quantity tiers when the product publishes a ladder, otherwise one record per SKU (colour or other variant, labeled in variant and sku_id) at the product MOQ. Excludes shipping, tax and customization; localized display strings are separate and not labeled USD.

### When to use

Read advertised unit prices in USD from source dollarPrice fields: quantity tiers when the product publishes a ladder, otherwise one record per SKU (colour or other variant, labeled in variant and sku_id) at the product MOQ. Excludes shipping, tax and customization; localized display strings are separate and not labeled USD.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/alibaba/b2b-price-tiers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `url` | string | Yes | Exact https://www.alibaba.com/product-detail/<slug>_<numeric-id>.html URL without query or fragment. Pattern: ^https://www\.alibaba\.com/product-detail/[A-Za-z0-9-]+_[0-9]{1,20}\.html$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": false,
  "observed_at_ms": 1789508227088,
  "records": [
    {
      "currency": "USD",
      "display_price": "$0.5338",
      "id": "1601651021684",
      "maximum_quantity": 4999,
      "minimum_quantity": 100,
      "unit": "piece",
      "unit_price": 0.38
    }
  ],
  "source_url": "https://www.alibaba.com/product-detail/Custom-Logo-Dishwasher-Microwave-Safe-Ceramic_1601651021684.html"
}
```

### Notes

- Data comes from Alibaba through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/alibaba/b2b-price-tiers.json`](../../../catalog/models/alibaba/b2b-price-tiers.json) · Store page: https://www.sandbase.ai/model/alibaba/b2b-price-tiers
