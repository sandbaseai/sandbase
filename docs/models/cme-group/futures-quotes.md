# CME Group Futures Quotes API: pricing, parameters and code examples

`cme-group/futures-quotes` · data API · CME Group · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Use for the current futures strip behind FedWatch (product 305, 30 Day Fed Funds) or any other CME futures product id from product_search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "cme-group/futures-quotes", "product_id": 305}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/futures-quotes', {'product_id': 305})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/futures-quotes", {
  "product_id": 305
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/futures-quotes", sandbase.Params{
	"product_id": 305,
})
```

Same call via the path form: `POST /v1/api/cme-group/futures-quotes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Return at most this many contracts, nearest expiration first (default: all).  |
| `product_id` | number | yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search.  |

## Details

This API returns delayed quotes and contract details for every listed expiration month of a specified CME Group futures product. It requires a numeric product ID and accepts an optional limit to cap the number of contracts returned. Returned data includes current trading prices, session high and low values, volume, and settlement reference prices.

### Use cases

- Retrieve the full 30-Day Federal Funds futures strip to evaluate rate expectations across upcoming maturities.
- Monitor intraday price movements, session ranges, and trading volumes across all active contract months for a commodity or index.
- Track upcoming contract expiration schedules and last trade dates alongside live market depth metrics.
- Pull pricing data for the nearest active expirations to plot yield curves or futures term structures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/futures-quotes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 305}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Return at most this many contracts, nearest expiration first (default: all). |
| `product_id` | number | Yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "contract_count": 60,
  "contracts": [
    {
      "change": "+0.0025",
      "close": null,
      "contract": "ZQZ6",
      "expiration_code": "Z6",
      "expiration_date": "2026-12-01",
      "expiration_month": "DEC 2026",
      "high": "95.9375",
      "is_front_month": false,
      "last": "95.935",
      "last_trade_date": "2026-12-31T06:00:00Z",
      "low": "95.9325",
      "md_key": "ZQZ6-XCBT-G",
      "open": "95.935",
      "percentage_change": "UNCH",
      "prior_settle": "95.9325",
      "updated": "2026-12-14T14:53:34.480Z",
      "volume": 17359
    }
  ],
  "exchange_code": "XCBT",
  "observed_at_ms": 1797263074180,
  "product_code": "ZQ",
  "product_id": 305,
  "product_name": "30 Day Federal Funds Futures",
  "quote_delay": "10 minutes",
  "quote_delayed": true,
  "trade_date": "14 Dec 2026",
  "url": "https://www.cmegroup.com/markets/interest-rates/stirs/30-day-federal-fund.html"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `product_id` | The unique numeric CME identifier for the requested futures product. |
| `quote_delay` | The delay duration applied to the quote data, typically '10 minutes'. |
| `contract_count` | The total number of contract expiration months available for this product. |
| `contracts[].contract` | The specific contract ticker symbol including the product code, month code, and year. |
| `contracts[].last` | The most recent trade price formatted as a string according to CME product precision. |
| `contracts[].change` | The net price change from the previous settlement, or 'UNCH' if unchanged. |
| `contracts[].prior_settle` | The official settlement price from the preceding trading day as a string. |
| `contracts[].volume` | The cumulative number of contracts traded during the current session. |
| `contracts[].last_trade_date` | The expiration timestamp indicating when trading ceases for the contract, in ISO 8601 UTC format. |
| `contracts[].is_front_month` | A boolean indicating whether the contract is the primary front-month contract. |

### Notes

- Prices are provided as raw strings rather than floating-point numbers to maintain exact exchange quotation formatting.
- Use the optional `limit` parameter to restrict the response to the nearest N expiration dates instead of retrieving all listed months.
- Numeric product IDs can be discovered using the [product-search](/apis/cme-group/product-search) endpoint, and end-of-day prices can be verified via [futures-settlements](/apis/cme-group/futures-settlements).
- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/futures-quotes.json`](../../../catalog/models/cme-group/futures-quotes.json) · Store page: https://www.sandbase.ai/model/cme-group/futures-quotes
