# EODHD Corporate Actions Dividends API: pricing, parameters and code examples

`eodhd/corporate-actions-dividends` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

List dividends paid by one stock or fund: ex-date, declaration, record and payment dates, adjusted and unadjusted amount, and currency.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/corporate-actions-dividends", "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/corporate-actions-dividends', {'ticker': 'AAPL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/corporate-actions-dividends", {
  "ticker": "AAPL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/corporate-actions-dividends", sandbase.Params{
	"ticker": "AAPL",
})
```

Same call via the path form: `POST /v1/api/eodhd/corporate-actions-dividends` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `to` | string |  | Window end, YYYY-MM-DD, inclusive.  |
| `from` | string |  | Ex-date window start, YYYY-MM-DD, inclusive. Omit for the full history.  |
| `ticker` | string | yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted.  |

## Details

This API returns historical dividend distributions for a single stock or fund, sorted chronologically from oldest to newest. It requires a ticker symbol formatted as SYMBOL.EXCHANGE, with optional date filters to constrain the ex-dividend date range. The payload includes both split-adjusted and unadjusted cash dividend amounts alongside key declaration, record, and payment dates.

### Use cases

- Reconstruct total return index series by compounding historical dividend cash flows.
- Verify the historical nominal dividend cash amounts paid per share on specific distribution dates.
- Evaluate long-term dividend growth trends and payout reliability across multi-year intervals.
- Audit historical ex-dividend, record, and payment dates for portfolio accounting and tax reconciliations.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/corporate-actions-dividends" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted. |
| `from` | string | No | Ex-date window start, YYYY-MM-DD, inclusive. Omit for the full history. |
| `to` | string | No | Window end, YYYY-MM-DD, inclusive. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "currency": "USD",
    "date": "1987-05-11",
    "declarationDate": "1987-04-22",
    "paymentDate": "1987-06-15",
    "period": null,
    "recordDate": "1987-05-15",
    "unadjustedValue": 0.12096,
    "value": 0.00054
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].date` | The ex-dividend date formatted as YYYY-MM-DD. |
| `[].declarationDate` | The date the company declared the dividend in YYYY-MM-DD format, or null if unavailable. |
| `[].recordDate` | The cutoff date to determine registered shareholders eligible for payout, formatted as YYYY-MM-DD, or null. |
| `[].paymentDate` | The date the dividend was paid out to shareholders formatted as YYYY-MM-DD, or null. |
| `[].period` | The distribution frequency or reporting period, which is often null for international securities. |
| `[].currency` | The ISO currency code of the dividend payout, which can differ from the quote currency. |
| `[].value` | The dividend amount per share adjusted for all historical stock splits up to the present day. |
| `[].unadjustedValue` | The nominal dividend amount per share as distributed on the original payment date. |

### Notes

- The ticker parameter accepts only a single symbol (e.g., AAPL.US); comma-separated queries are not supported.
- Fields such as declarationDate, recordDate, paymentDate, and period are frequently null for instruments listed outside North America.
- To adjust historic share counts alongside dividend payouts, pair this endpoint with [eodhd/corporate-actions-splits](/apis/eodhd/corporate-actions-splits).
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/corporate-actions-dividends.json`](../../../catalog/models/eodhd/corporate-actions-dividends.json) · Store page: https://www.sandbase.ai/model/eodhd/corporate-actions-dividends
