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
  -d '{"model": "cme-group/futures-settlements", "product_id": 305}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/futures-settlements', {'product_id': 305})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/futures-settlements", {
  "product_id": 305
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/futures-settlements", sandbase.Params{
	"product_id": 305,
})
```

Same call via the path form: `POST /v1/api/cme-group/futures-settlements` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `product_id` | number | yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search.  |
| `trade_date` | string |  | Trade date YYYY-MM-DD; must be one of available_trade_dates (CME keeps roughly the last five sessions). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$.  |

## Details

This API returns official daily settlement prices, open/high/low/last quotes, trading volume, and open interest for every contract month of a specified CME futures product. Requests require a numeric CME product identifier and accept an optional trade date formatted as YYYY-MM-DD. When no date is provided, the API returns data for the most recently available trading session.

### Use cases

- Marking derivative portfolios and swap hedges to market using official exchange settlements.
- Deriving implied rate curves across Fed Funds or SOFR futures contract months.
- Tracking open interest and trading volume distribution along a product's delivery strip.
- Retrieving recent daily settlement histories across available trading sessions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/futures-settlements" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 305}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `product_id` | number | Yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search. |
| `trade_date` | string | No | Trade date YYYY-MM-DD; must be one of available_trade_dates (CME keeps roughly the last five sessions). Pattern: ^[0-9]{4}-[0-9]{2}-[0-9]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "available_trade_dates": [
    {
      "report_type": "Final",
      "trade_date": "2026-12-11"
    }
  ],
  "months": [
    {
      "change": ".0000",
      "high": "95.9375",
      "last": "95.9375",
      "low": "95.9325",
      "month": "DEC 26",
      "open": "95.9350",
      "open_interest": 439122,
      "settle": "95.9325",
      "settle_value": 95.9325,
      "volume": 77011
    }
  ],
  "observed_at_ms": 1797263074580,
  "product_id": 305,
  "product_name": "30 Day Federal Funds Future",
  "report_type": "Final",
  "source_url": "https://www.cmegroup.com/CmeWS/mvc/Settlements/Futures/Settlements/305/FUT",
  "total": {
    "open_interest": 2197046,
    "volume": 544600
  },
  "trade_date": "2026-12-11",
  "update_time": "Friday, 11 Dec 2026 11:55 PM"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `trade_date` | The trade date for the settlement report in YYYY-MM-DD format. |
| `available_trade_dates[].trade_date` | An available session date in YYYY-MM-DD format that can be passed to the trade_date parameter. |
| `months[].month` | The contract delivery month and year code, such as 'DEC 26'. |
| `months[].settle` | The official daily settlement price for the contract month, formatted as a string. |
| `months[].settle_value` | The official daily settlement price represented as a numeric float. |
| `months[].volume` | The number of contracts traded during the session for this contract month. |
| `months[].open_interest` | The number of open, unsettled contracts at the end of the session for this contract month. |
| `total.volume` | The aggregate number of contracts traded across all active months for the product. |
| `total.open_interest` | The aggregate open interest across all active months for the product. |

### Notes

- Historical queries are restricted to dates listed in available_trade_dates, which typically covers only the last five trading sessions.
- You can look up the numeric product_id for a symbol using [cme-group/product-search](/apis/cme-group/product-search).
- To access real-time intraday quotes prior to end-of-day settlement finalization, use [cme-group/futures-quotes](/apis/cme-group/futures-quotes).
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/futures-settlements.json`](../../../catalog/models/cme-group/futures-settlements.json) · Store page: https://www.sandbase.ai/model/cme-group/futures-settlements
