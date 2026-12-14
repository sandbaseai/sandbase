# EODHD Symbols Search API: pricing, parameters and code examples

`eodhd/symbols-search` · data API · EODHD · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.2 per call · **Modes:** sync

Resolve a company name, ticker, or ISIN to EODHD tickers, with exchange, type, country, currency, ISIN, primary-listing flag, and previous close.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.2)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "eodhd/symbols-search", "query_string": "AAPL"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('eodhd/symbols-search', {'query_string': 'AAPL'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("eodhd/symbols-search", {
  "query_string": "AAPL"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "eodhd/symbols-search", sandbase.Params{
	"query_string": "AAPL",
})
```

Same call via the path form: `POST /v1/api/eodhd/symbols-search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `type` | string |  | Asset type filter.  |
| `limit` | number |  | Matches to return, 1 to 50. Default 15.  |
| `exchange` | string |  | Exchange code filter, such as US, LSE, or FOREX.  |
| `query_string` | string | yes | Ticker, company name, or ISIN, such as AAPL, Apple Inc, or US0378331005.  |

## Details

This API searches active financial instruments and returns matching symbols ranked by popularity, alongside their exchange, asset type, ISIN, currency, and previous close price. It requires a search query containing a ticker symbol, company name, or ISIN, and supports optional filtering by exchange, asset type, and result limit.

### Use cases

- Resolve a company name or ISIN to its canonical exchange ticker symbol for downstream data fetching.
- Identify the primary exchange listing for companies traded across multiple international venues.
- Power symbol autocompletion and search inputs within portfolio or market analysis interfaces.
- Verify the trading currency and asset classification of an unfamiliar ticker symbol.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/eodhd/symbols-search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query_string": "AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `query_string` | string | Yes | Ticker, company name, or ISIN, such as AAPL, Apple Inc, or US0378331005. |
| `limit` | number | No | Matches to return, 1 to 50. Default 15. |
| `type` | string | No | Asset type filter. |
| `exchange` | string | No | Exchange code filter, such as US, LSE, or FOREX. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
[
  {
    "Code": "AAPL",
    "Country": "USA",
    "Currency": "USD",
    "Exchange": "US",
    "ISIN": "US0378331005",
    "Name": "Apple Inc.",
    "Type": "Common Stock",
    "isPrimary": true,
    "previousClose": 338.65,
    "previousCloseDate": "2026-12-11"
  }
]
```

### Response fields

| Field | Meaning |
|---|---|
| `[].Code` | The trading symbol or ticker code for the security. |
| `[].Exchange` | The exchange code where the security is traded, such as US or TO. |
| `[].Name` | The full name or title of the security or company. |
| `[].Type` | The asset class or security type, such as Common Stock. |
| `[].Country` | The country where the listing exchange is located. |
| `[].Currency` | The three-letter currency code used for pricing the asset. |
| `[].ISIN` | The International Securities Identification Number assigned to the security. |
| `[].isPrimary` | Boolean flag indicating whether this is the primary listing for the underlying company. |
| `[].previousClose` | The closing price recorded on the previous trading session. |
| `[].previousCloseDate` | The date of the previous trading session close in YYYY-MM-DD format. |

### Notes

- Combine Code and Exchange into the format CODE.EXCHANGE (for example, AAPL.US) to query endpoints like [eodhd/prices-eod](/apis/eodhd/prices-eod) and [eodhd/fundamentals-company](/apis/eodhd/fundamentals-company).
- Results only include active instruments; delisted securities are excluded.
- The limit parameter accepts values from 1 to 50 and defaults to 15 when omitted.
- If no symbols match the query criteria, the API returns an empty array.
- Data comes from EODHD and is returned as the source publishes it.

### Pricing

$0.2 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/eodhd/symbols-search.json`](../../../catalog/models/eodhd/symbols-search.json) · Store page: https://www.sandbase.ai/model/eodhd/symbols-search
