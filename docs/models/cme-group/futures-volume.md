# CME Group Futures Volume API: pricing, parameters and code examples

`cme-group/futures-volume` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for liquidity and positioning in the Fed Funds or SOFR futures contracts FedWatch is derived from.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/futures-volume", "product_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/futures-volume', {'product_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/futures-volume", {
  "product_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/futures-volume", sandbase.Params{
	"product_id": 10,
})
```

Same call via the path form: `POST /v1/api/cme-group/futures-volume` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | number | yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search.  |
| `trade_date` | string |  | Trade date YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

Daily volume and open interest by contract month for one CME futures product on one trade date (CmeWS Volume Details, preliminary report): Globex, open outcry, ClearPort and block volume, deliveries, open interest at close and its change, with totals. Without trade_date the latest settlement date is used (one extra request).

### When to use

Use for liquidity and positioning in the Fed Funds or SOFR futures contracts FedWatch is derived from.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/futures-volume" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | number | Yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search. |
| `trade_date` | string | No | Trade date YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "months": [
    {
      "block_volume": 0,
      "clearport": 0,
      "deliveries": 0,
      "globex": 14731,
      "month": "SEP 2026",
      "open_interest_at_close": 334008,
      "open_interest_change": 8248,
      "open_outcry": 0,
      "total_volume": 14731
    }
  ],
  "observed_at_ms": 1790908495809,
  "product_id": 305,
  "source_url": "https://www.cmegroup.com/CmeWS/mvc/Volume/Details/F/305",
  "totals": {
    "block_volume": 6800,
    "clearport": 6800,
    "deliveries": 0,
    "globex": 773343,
    "month": "-",
    "open_interest_at_close": 2646405,
    "open_interest_change": 68358,
    "open_outcry": 0,
    "total_volume": 780143
  },
  "trade_date": "2026-09-30",
  "update_time": "2026-10-01T06:20:06.000Z"
}
```

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/futures-volume.json`](../../../catalog/models/cme-group/futures-volume.json) · Store page: https://www.sandbase.ai/model/cme-group/futures-volume
