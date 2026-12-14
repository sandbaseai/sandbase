# Best Buy Pricing API: pricing, parameters and code examples

`bestbuy/pricing` · data API · Best Buy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get displayed US pricing, condition and mobile-contract terms.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

The Best Buy Pricing API returns displayed US retail pricing, discount amounts, condition, seller data, and carrier contract terms for a specific item. It requires a single Best Buy SKU formatted as a numeric string.

### Use cases

- Compare device purchase options and pricing across mobile network carriers.
- Display current versus regular retail pricing on e-commerce comparison tools.
- Verify whether a product listing is sold directly as first-party inventory or by a third party.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "condition": "new",
  "country": "US",
  "observed_at_ms": 1797150526592,
  "price": {
    "currency": "USD",
    "current": 539.99,
    "mobile_contracts": [
      {
        "carrierCode": "VEZ",
        "customerPrice": 439.99,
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

### Response fields

| Field | Meaning |
|---|---|
| `sku` | The unique product SKU identifier. |
| `condition` | The retail condition of the item, such as new. |
| `price.mobile_contracts[]` | Array of carrier contract options and contract-specific pricing. |
| `price.mobile_contracts[].carrierCode` | Code designating the mobile network carrier, such as ATT or VEZ. |
| `seller.classification` | The vendor classification of the merchant, such as 1P for direct retail. |

### Notes

- The sku parameter must be a numeric string between 6 and 8 digits.
- To retrieve general catalog details or inventory status for a SKU, use [bestbuy/product](/apis/bestbuy/product) or [bestbuy/availability](/apis/bestbuy/availability).
- Data comes from Best Buy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/bestbuy/pricing.json`](../../../catalog/models/bestbuy/pricing.json) · Store page: https://www.sandbase.ai/model/bestbuy/pricing
