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
  -d '{"model": "cme-group/contract-specs", "product_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/contract-specs', {'product_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/contract-specs", {
  "product_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/contract-specs", sandbase.Params{
	"product_id": 10,
})
```

Same call via the path form: `POST /v1/api/cme-group/contract-specs` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | number | yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search.  |

## Details

Contract specifications for one CME product from CmeWS: codes (Globex, clearing, ClearPort), contract unit, price quotation, minimum price fluctuation, listed contracts, settlement method and procedures, trading hours and termination of trading, as plain text.

### When to use

Use to understand a product found with product_search before reading its quotes or settlements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/contract-specs" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | number | Yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1790908510938,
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

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/contract-specs.json`](../../../catalog/models/cme-group/contract-specs.json) · Store page: https://www.sandbase.ai/model/cme-group/contract-specs
