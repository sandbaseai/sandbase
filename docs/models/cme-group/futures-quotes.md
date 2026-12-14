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
  -d '{"model": "cme-group/futures-quotes", "product_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('cme-group/futures-quotes', {'product_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("cme-group/futures-quotes", {
  "product_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "cme-group/futures-quotes", sandbase.Params{
	"product_id": 10,
})
```

Same call via the path form: `POST /v1/api/cme-group/futures-quotes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Return at most this many contracts, nearest expiration first (default: all).  |
| `product_id` | number | yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search.  |

## Details

Delayed (10 minute) quotes for every listed contract month of one CME futures product from the CmeWS quotes v2 JSON: last, change, prior settle, open/high/low, volume and expiration data per contract. Prices are kept as the strings CME posts.

### When to use

Use for the current futures strip behind FedWatch (product 305, 30 Day Fed Funds) or any other CME futures product id from product_search.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/cme-group/futures-quotes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"product_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `limit` | number | No | Return at most this many contracts, nearest expiration first (default: all). |
| `product_id` | number | Yes | CME numeric product id, e.g. 305 (30 Day Federal Funds, ZQ), 8462 (Three-Month SOFR, SR3), 8463 (One-Month SOFR, SR1). Discover it with product_search. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "contract_count": 60,
  "contracts": [
    {
      "change": "+0.0025",
      "close": null,
      "contract": "ZQV6",
      "expiration_code": "V6",
      "expiration_date": "2026-10-01",
      "expiration_month": "OCT 2026",
      "high": "96.1175",
      "is_front_month": false,
      "last": "96.1175",
      "last_trade_date": "2026-10-30T05:00:00Z",
      "low": "96.115",
      "md_key": "ZQV6-XCBT-G",
      "open": "96.1175",
      "percentage_change": "UNCH",
      "prior_settle": null,
      "updated": "2026-10-02T02:12:26.239Z",
      "volume": 13730
    }
  ],
  "exchange_code": "XCBT",
  "observed_at_ms": 1790908481931,
  "product_code": "ZQ",
  "product_id": 305,
  "product_name": "30 Day Federal Funds Futures",
  "quote_delay": "10 minutes",
  "quote_delayed": true,
  "trade_date": "02 Oct 2026",
  "url": "https://www.cmegroup.com/markets/interest-rates/stirs/30-day-federal-fund.html"
}
```

### Notes

- Data comes from CME Group and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/cme-group/futures-quotes.json`](../../../catalog/models/cme-group/futures-quotes.json) · Store page: https://www.sandbase.ai/model/cme-group/futures-quotes
