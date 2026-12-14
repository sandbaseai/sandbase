# EODHD Fundamentals Company API: pricing, parameters and code examples

`eodhd/fundamentals-company` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.2 per call · **Modes:** sync

Read company fundamentals for one listed stock, ETF, fund, or index on any of EODHD's 70+ exchanges, not only SEC filers: profile, highlights, valuation, share stats, holders, earnings history and trend, and yearly or…

## Pricing

- **$0.2 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/fundamentals-company", "ticker": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/fundamentals-company', {'ticker': 'AAPL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/fundamentals-company", {
  "ticker": "AAPL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/fundamentals-company", sandbase.Params{
	"ticker": "AAPL",
})
```

Same call via the path form: `POST /v1/api/eodhd/fundamentals-company` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `filter` | string |  | One section or field, nested with ::, several comma-separated. Examples: General, Highlights, Valuation, Financials::Balance_Sheet::yearly, General::Code. A single missing field answers the string NA. The cost is 10…  |
| `ticker` | string | yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted.  |

## Details

One object keyed by section. Stocks carry General, Highlights, Valuation, SharesStats, Technicals, SplitsDividends, Holders, InsiderTransactions, outstandingShares, Earnings, and Financials. ETFs, funds, and indices carry their own sections, such as ETF_Data or Components. With filter, only the named sections, or a bare value for one field. A 404 costs nothing.

### When to use

Read company fundamentals for one listed stock, ETF, fund, or index on any of EODHD's 70+ exchanges, not only SEC filers: profile, highlights, valuation, share stats, holders, earnings history and trend, and yearly or quarterly balance sheet, income statement, and cash flow. Pass filter to keep the response small. A successful call costs 10 Firecrawl credits. Use symbols/search first when only a name is known, and prices/eod for price history.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/fundamentals-company" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"ticker": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `ticker` | string | Yes | One ticker as SYMBOL.EXCHANGE, such as AAPL.US, BP.LSE, SAP.XETRA, EURUSD.FOREX, or BTC-USD.CC. A comma-separated list is not accepted. |
| `filter` | string | No | One section or field, nested with ::, several comma-separated. Examples: General, Highlights, Valuation, Financials::Balance_Sheet::yearly, General::Code. A single missing field answers the string NA. The cost is 10 API calls either way. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "General": {},
  "Highlights": {},
  "Valuation": {},
  "SharesStats": {},
  "Technicals": {},
  "SplitsDividends": {},
  "Holders": {},
  "Earnings": {},
  "Financials": {}
}
```

### Notes

- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/fundamentals-company.json`](../../../catalog/models/eodhd/fundamentals-company.json) · Store page: https://www.sandbase.ai/model/eodhd/fundamentals-company
