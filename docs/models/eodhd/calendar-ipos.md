# EODHD Calendar Ipos API: pricing, parameters and code examples

`eodhd/calendar-ipos` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

List IPO filings, expected listings, and priced deals in a date window worldwide, with price range, offer price, shares, and deal status.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/calendar-ipos"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/calendar-ipos', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/calendar-ipos", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/calendar-ipos", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/eodhd/calendar-ipos` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | First-trading-date window end, YYYY-MM-DD. Default from plus 7 days. At most 366 days after from, and to needs from.  |
| `from` | string |  | First-trading-date window start, YYYY-MM-DD. Default today.  |

## Details

This API returns IPO calendar events, including initial filings, expected listings, and finalized pricing data across global exchanges. It filters results using optional `from` and `to` date parameters representing the first trading date window.

### Use cases

- Tracking upcoming stock market listings and their scheduled start dates.
- Monitoring deal progress as an issuance moves from filed to expected or priced status.
- Extracting preliminary share counts and price ranges to assess deal size.
- Flagging newly priced IPOs to prepare automated ticker tracking upon listing.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/calendar-ipos" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `from` | string | No | First-trading-date window start, YYYY-MM-DD. Default today. |
| `to` | string | No | First-trading-date window end, YYYY-MM-DD. Default from plus 7 days. At most 366 days after from, and to needs from. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "description": "Historical and upcoming IPOs",
  "from": "2026-12-13",
  "ipos": [
    {
      "amended_date": "2026-12-14",
      "code": "TACK.US",
      "currency": null,
      "deal_type": "Expected",
      "exchange": "NYSE",
      "filing_date": "2026-12-14",
      "name": "Amplify ETF Trust",
      "offer_price": 0,
      "price_from": 0,
      "price_to": 0,
      "shares": 0,
      "start_date": "2026-12-14"
    }
  ],
  "to": "2026-12-20",
  "type": "IPOs"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `ipos[].code` | Ticker symbol and exchange code assigned to the security, such as TACK.US. |
| `ipos[].name` | Legal name of the issuing company or entity. |
| `ipos[].exchange` | Name of the stock exchange where the shares are listing. |
| `ipos[].deal_type` | Current stage of the offering, such as Expected, Filed, or Priced. |
| `ipos[].start_date` | Expected or confirmed first day of public trading in YYYY-MM-DD format. |
| `ipos[].price_from` | Lower bound of the proposed share price range, or 0 if unannounced. |
| `ipos[].price_to` | Upper bound of the proposed share price range, or 0 if unannounced. |
| `ipos[].offer_price` | Finalized share offer price, or 0 if the offering has not yet priced. |
| `ipos[].shares` | Total number of shares offered in the transaction, or 0 if not yet disclosed. |

### Notes

- Date parameters must use the `YYYY-MM-DD` format; specifying `to` requires `from`, and the window cannot exceed 366 days.
- The `ipos` array is not pre-sorted, and a single deal can appear multiple times if it has entries across different filing or pricing stages.
- Numeric metrics like `offer_price`, `price_from`, `price_to`, and `shares` return `0` when values have not yet been determined.
- After an IPO begins trading, retrieve detailed company data by querying [eodhd/fundamentals-company](/apis/eodhd/fundamentals-company) with the new ticker symbol.
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/calendar-ipos.json`](../../../catalog/models/eodhd/calendar-ipos.json) · Store page: https://www.sandbase.ai/model/eodhd/calendar-ipos
