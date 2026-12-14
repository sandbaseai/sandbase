# CME Group Contract Specs API: pricing, parameters and code examples

`cme-group/contract-specs` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use to understand a product found with product_search before reading its quotes or settlements.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/contract-specs", "product_id": 305}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/contract-specs', {'product_id': 305})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/contract-specs", {
  "product_id": 305
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/contract-specs", sandbase.Params{
	"product_id": 305,
})
```

Same call via the path form: `POST /v1/api/cme-group/contract-specs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | number | yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search.  |

## Details

This API retrieves contract specifications for a specific CME Group product, including trading codes, contract units, tick sizes, and settlement terms. It requires a numeric CME product identifier as input. The returned details provide product rules and metadata before requesting price or settlement feeds.

### Use cases

- Verify ticker mappings across Globex, ClearPort, and clearing venues for order routing.
- Check contract unit values and minimum price increments to calculate tick values and contract sizing.
- Review trading schedules and termination rules to automate rollover workflows ahead of contract expiration.
- Confirm cash or physical delivery settlement procedures for risk and post-trade processing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/contract-specs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 305}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | number | Yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "codes": {
    "clearing": "41",
    "clearport": "41",
    "globex": "ZQ"
  },
  "contract_unit": "$4,167 x Contract IMM Index",
  "guid": "UPREYPAUSDHX",
  "listed_contracts": [
    {
      "label": "Default",
      "text": "Monthly contracts listed for 60 consecutive months"
    }
  ],
  "minimum_price_fluctuation": [
    {
      "label": "Default",
      "text": "1/2 of one basis point (0.005) = $20.835 Beginning at 5:00 p.m. CT on the Sunday preceding the first business day of the spot month: 1/4 of one basis point (..."
    }
  ],
  "observed_at_ms": 1797263073686,
  "price_quotation": "Contract IMM Index = 100 minus R R = arithmetic average of daily effective federal funds rates during contract month. E.g., a price quote of 92.75 signifies ...",
  "product_group": "Interest Rate",
  "product_id": 305,
  "product_name": "30-Day Federal Fund Futures",
  "product_sub_group": "Stirs",
  "settlement_method": "Financially Settled",
  "settlement_procedures": "Expiring contracts are cash settled against the average daily Fed Funds overnight rate for the delivery month, rounded to the nearest one-tenth of one basis ...",
  "source_url": "https://www.cmegroup.com/CmeWS/mvc/ContractSpecs/List/productId/305",
  "termination_of_trading": [
    {
      "label": "Default",
      "text": "Trading terminates on the last business day of the contract month."
    }
  ],
  "trading_hours": [
    {
      "label": "CME Globex",
      "text": "Sunday - Friday 6:00 p.m. - 5:00 p.m.ET (5:00 p.m. - 4:00 p.m. CT). Monday - Thursday 5:00 p.m. - 6:00 p.m. ET (4:00 p.m. - 5:00 p.m. CT) daily maintenance p..."
    }
  ],
  "underlying": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `product_id` | The unique numeric CME product identifier passed in the request. |
| `codes.globex` | The ticker symbol used to identify and trade the instrument on CME Globex. |
| `codes.clearing` | The code representing the product for clearing and post-trade reconciliation. |
| `contract_unit` | The defined notional size or index multiplier underlying one futures or options contract. |
| `minimum_price_fluctuation[].text` | Text describing the minimum allowable price increment (tick size) and its dollar value. |
| `settlement_method` | The delivery mechanism applied at contract expiration, such as 'Financially Settled'. |
| `termination_of_trading[].text` | The rule establishing the exact date and time when trading ceases for an expiring contract month. |
| `trading_hours[].text` | The schedule of active market hours and maintenance windows for a designated platform. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the contract specification data was captured. |

### Notes

- Locate the required numeric `product_id` using [cme-group/product-search](/apis/cme-group/product-search).
- Most descriptive attributes, such as trading hours, tick rules, and expiration schedules, are returned as plain-text descriptions grouped under structured labels.
- Combine these specifications with [cme-group/futures-settlements](/apis/cme-group/futures-settlements) or [cme-group/futures-quotes](/apis/cme-group/futures-quotes) to price and evaluate contracts correctly.
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/contract-specs.json`](../../../catalog/models/cme-group/contract-specs.json) · Store page: https://www.sandbase.ai/model/cme-group/contract-specs
