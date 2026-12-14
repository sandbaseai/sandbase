# Fiscal.ai Prices Daily API: pricing, parameters and code examples

`fiscal-ai/prices-daily` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Call for a daily close series.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/prices-daily"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/prices-daily', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/prices-daily", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/prices-daily", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/prices-daily` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `latest` | boolean |  | Return only the most recent bar, ignoring the date window.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `endDate` | string |  | Inclusive end date, ISO 8601.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `startDate` | string |  | Inclusive start date, ISO 8601.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |

## Details

The Fiscal.ai Prices Daily API returns historical end-of-day price bars for a single security listing, ordered with the most recent date first. It requires a security identifier such as a ticker and exchange, companyKey, or CIK, and optionally accepts an ISO 8601 date range or a flag for only the latest bar. All returned pricing data is split-adjusted per listing.

### Use cases

- Plotting split-adjusted historical close price charts for a company listing over a custom date range.
- Fetching the single most recent closing price and trading volume to update security watchlist metrics.
- Calculating historical daily returns and moving averages for algorithmic trading models.
- Analyzing historical trading volume shifts around corporate announcements or earnings dates.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/prices-daily" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"companyKey": "NASDAQ_AAPL"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `fscl` | string | No | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls. |
| `companyKey` | string | No | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`. |
| `ticker` | string | No | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it. |
| `exchange` | string | No | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing. |
| `cusip` | string | No | CUSIP of the security. Licensed identifier. |
| `isin` | string | No | ISIN of the security. Licensed identifier. |
| `figi` | string | No | OpenFIGI identifier of the security. Licensed identifier. |
| `cik` | string | No | SEC Central Index Key. Use when a company has no ticker, or after a rename. |
| `startDate` | string | No | Inclusive start date, ISO 8601. |
| `endDate` | string | No | Inclusive end date, ISO 8601. |
| `latest` | boolean | No | Return only the most recent bar, ignoring the date window. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "exchangeCode": "NASDAQ",
  "listingFiscalIdentifier": "FSCLL2EQZ5FXT551",
  "operatingMic": "XNAS",
  "prices": [
    {
      "closePrice": 340.08,
      "date": "2026-12-14",
      "openPrice": 338.65,
      "volume": 1
    }
  ],
  "segmentMic": "XNGS",
  "ticker": "AAPL",
  "tradingCurrency": "USD",
  "tradingStatus": "active"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `exchangeCode` | Code of the exchange where the security is listed, such as NASDAQ. |
| `listingFiscalIdentifier` | Fiscal.ai unique identifier assigned to this specific listing. |
| `operatingMic` | Market Identifier Code (ISO 10383) of the operating exchange, such as XNAS. |
| `segmentMic` | Market Identifier Code (ISO 10383) of the specific market segment, such as XNGS. |
| `ticker` | Ticker symbol of the listing within the identified exchange. |
| `tradingCurrency` | Three-letter ISO 4217 currency code used for trading prices, such as USD. |
| `tradingStatus` | Current trading state of the security listing, such as active. |
| `prices[].date` | Trading day for the price bar formatted as an ISO 8601 date (YYYY-MM-DD). |
| `prices[].openPrice` | Split-adjusted opening price for the day in the listing trading currency. |
| `prices[].closePrice` | Split-adjusted closing price for the day in the listing trading currency. |

### Notes

- Prices are already split-adjusted; use [fiscal-ai/prices-splits](/apis/fiscal-ai/prices-splits) if you require the raw historical split events and adjustment factors.
- Setting `latest` to true ignores `startDate` and `endDate` and returns only the single most recent daily price bar.
- Pass `exchange` alongside `ticker` to resolve ambiguous ticker symbols, or use `fscl` to track companies across ticker changes and relistings.
- For minute-by-minute or same-day price movement, use [fiscal-ai/prices-intraday](/apis/fiscal-ai/prices-intraday).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/prices-daily.json`](../../../catalog/models/fiscal-ai/prices-daily.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/prices-daily
