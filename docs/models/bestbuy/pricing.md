# Best Buy Pricing API: pricing, parameters and code examples

`bestbuy/pricing` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get displayed US pricing, condition and mobile-contract terms.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bestbuy/pricing", "sku": "6507524"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('bestbuy/pricing', {'sku': '6507524'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("bestbuy/pricing", {
  "sku": "6507524"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "bestbuy/pricing", sandbase.Params{
	"sku": "6507524",
})
```

Same call via the path form: `POST /v1/api/bestbuy/pricing` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sku` | string | yes | Pattern: ^[0-9]{6,8}$.  |

## Details

Get displayed US pricing, condition and mobile-contract terms.

### When to use

Get displayed US pricing, condition and mobile-contract terms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/bestbuy/pricing" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"sku": "6507524"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `sku` | string | Yes | Pattern: ^[0-9]{6,8}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "condition": "new",
  "country": "US",
  "observed_at_ms": 1788825600000,
  "price": {
    "currency": "USD",
    "current": 539.99,
    "mobile_contracts": [
      {
        "carrierCode": "VEZ",
        "customerPrice": 539.99,
        "isDefaultContract": true,
        "numberOfPayments": 1,
        "purchaseType": "FULL_SRP",
        "regularPrice": 599.99
      }
    ],
    "regular": 599.99,
    "restricted_message": null,
    "savings": 60,
    "savings_percent": 10
  },
  "seller": {
    "classification": "1P",
    "id": "bby"
  },
  "sku": "6507524"
}
```

### Notes

- Data comes from Best Buy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/pricing.json`](../../../catalog/models/bestbuy/pricing.json) · Store page: https://www.sandbase.ai/model/bestbuy/pricing
