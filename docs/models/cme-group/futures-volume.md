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
  -d '{"model": "cme-group/futures-volume", "product_id": 305}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/futures-volume', {'product_id': 305})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/futures-volume", {
  "product_id": 305
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/futures-volume", sandbase.Params{
	"product_id": 305,
})
```

Same call via the path form: `POST /v1/api/cme-group/futures-volume` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | number | yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search.  |
| `trade_date` | string |  | Trade date YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API returns daily trading volume, delivery numbers, and open interest broken down by contract month for a specified CME futures product on a single trade date. It requires a numeric product identifier and optionally accepts a specific trade date formatted as YYYY-MM-DD. When no date is supplied, it defaults to the latest available settlement date.

### Use cases

- Monitor market liquidity across delivery months for 30-Day Federal Funds or SOFR futures contracts.
- Track shifts in open interest to identify capital inflows or contract roll activity ahead of expiry.
- Analyze execution venue distribution by comparing electronic Globex volume against ClearPort, block trades, and open outcry.
- Audit daily physical or cash deliveries alongside aggregate contract totals for post-trade settlement analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/futures-volume" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 305}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | number | Yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search. |
| `trade_date` | string | No | Trade date YYYY-MM-DD. Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "months": [
    {
      "block_volume": 0,
      "clearport": 0,
      "deliveries": 0,
      "globex": 77011,
      "month": "DEC 2026",
      "open_interest_at_close": 445654,
      "open_interest_change": 6532,
      "open_outcry": 0,
      "total_volume": 77011
    }
  ],
  "observed_at_ms": 1797263073880,
  "product_id": 305,
  "source_url": "https://www.cmegroup.com/CmeWS/mvc/Volume/Details/F/305",
  "totals": {
    "block_volume": 0,
    "clearport": 0,
    "deliveries": 0,
    "globex": 544600,
    "month": "-",
    "open_interest_at_close": 2250737,
    "open_interest_change": 53691,
    "open_outcry": 0,
    "total_volume": 544600
  },
  "trade_date": "2026-12-11",
  "update_time": "2026-12-12T06:40:06.000Z"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `months[].month` | Contract expiration month and year label, formatted as month abbreviation and four-digit year (e.g., 'DEC 2026'). |
| `months[].total_volume` | Total number of contracts traded during the session across all trading venues for that contract month. |
| `months[].globex` | Volume of contracts executed via the CME Globex electronic trading platform. |
| `months[].block_volume` | Number of contracts executed off-exchange as privately negotiated block trades. |
| `months[].deliveries` | Number of delivery notices or contracts delivered for the given expiry month. |
| `months[].open_interest_at_close` | Total open contracts outstanding at the end of the trading session for that contract month. |
| `months[].open_interest_change` | Net change in open interest compared to the previous trading session's close. |
| `totals` | Aggregated trading statistics and open interest figures across all active contract months. |
| `trade_date` | The trade date corresponding to the reported volume and open interest figures, formatted as YYYY-MM-DD. |
| `update_time` | Timestamp indicating when the volume and open interest report was generated, in ISO 8601 UTC format. |

### Notes

- Look up valid numeric product IDs such as 305 (Federal Funds) or 8462 (Three-Month SOFR) using the [cme-group/product-search](/apis/cme-group/product-search) API.
- The optional `trade_date` parameter must strictly match the `YYYY-MM-DD` regex pattern; omitting it fetches the most recent settlement date.
- Pair volume and open interest data with daily close and settlement prices from the [cme-group/futures-settlements](/apis/cme-group/futures-settlements) API.
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/futures-volume.json`](../../../catalog/models/cme-group/futures-volume.json) · Store page: https://www.sandbase.ai/model/cme-group/futures-volume
