# CME Group Futures Settlements API: pricing, parameters and code examples

`cme-group/futures-settlements` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for official daily settlement prices of the Fed Funds or SOFR futures strip, or any CME futures product.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/futures-settlements", "product_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/futures-settlements', {'product_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/futures-settlements", {
  "product_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/futures-settlements", sandbase.Params{
	"product_id": 10,
})
```

Same call via the path form: `POST /v1/api/cme-group/futures-settlements` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | number | yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search.  |
| `trade_date` | string |  | Trade date YYYY-MM-DD; must be one of available_trade_dates (CME keeps roughly the last five sessions). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Daily futures settlements for one CME product on one trade date from CmeWS: settle, open/high/low/last, change, volume and open interest per contract month plus the total row, and the list of trade dates CME currently offers. Without trade_date the latest available date is used (one extra request).

### When to use

Use for official daily settlement prices of the Fed Funds or SOFR futures strip, or any CME futures product.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/futures-settlements" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | number | Yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search. |
| `trade_date` | string | No | Trade date YYYY-MM-DD; must be one of available_trade_dates (CME keeps roughly the last five sessions). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_trade_dates": [
    {
      "report_type": "Final",
      "trade_date": "2026-09-30"
    }
  ],
  "months": [
    {
      "change": "-.0025",
      "high": "96.2550",
      "last": "96.2550",
      "low": "96.2525",
      "month": "SEP 26",
      "open": "96.2550",
      "open_interest": 325760,
      "settle": "96.2525",
      "settle_value": 96.2525,
      "volume": 14731
    }
  ],
  "observed_at_ms": 1790908488633,
  "product_id": 305,
  "product_name": "30 Day Federal Funds Future",
  "report_type": "Final",
  "source_url": "https://www.cmegroup.com/CmeWS/mvc/Settlements/Futures/Settlements/305/FUT",
  "total": {
    "open_interest": 2578047,
    "volume": 773343
  },
  "trade_date": "2026-09-30",
  "update_time": "Wednesday, 30 Sep 2026 11:55 PM"
}
```

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/futures-settlements.json`](../../../catalog/models/cme-group/futures-settlements.json) · Store page: https://www.sandbase.ai/model/cme-group/futures-settlements
