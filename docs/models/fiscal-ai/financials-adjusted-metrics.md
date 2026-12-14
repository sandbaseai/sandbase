# Fiscal.ai Financials Adjusted Metrics API: pricing, parameters and code examples

`fiscal-ai/financials-adjusted-metrics` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Call when comparing against analyst estimates or consensus, which are quoted on an adjusted basis rather than a GAAP one.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/financials-adjusted-metrics"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-adjusted-metrics', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-adjusted-metrics", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-adjusted-metrics", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-adjusted-metrics` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `currency` | string |  | ISO 4217 code to convert into, for example USD or EUR. Defaults to the company's own reporting currency, and the response carries the rate that was applied.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |
| `periodType` | string |  | Comma-separated period filter: annual, quarterly, semi-annual, ltm, ytd, latest. Defaults to annual.  |

## Details

This API returns company-reported adjusted and non-GAAP financial metrics across reporting periods, alongside source filing links and conversion details. It requires a company identifier such as `companyKey`, `ticker` with `exchange`, or the permanent `fscl` ID. Callers can optionally filter by period type and convert values into a target currency.

### Use cases

- Benchmark corporate earnings performance against sell-side consensus figures that use non-GAAP definitions.
- Extract management-adjusted EBITDA, free cash flow, and operating margins across multiple fiscal quarters or years.
- Verify the underlying SEC source documents, page numbers, and filings for non-GAAP reconciliation line items.
- Convert historical adjusted company performance into a unified currency for multi-company comparisons.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-adjusted-metrics" \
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
| `periodType` | string | No | Comma-separated period filter: annual, quarterly, semi-annual, ltm, ytd, latest. Defaults to annual. |
| `currency` | string | No | ISO 4217 code to convert into, for example USD or EUR. Defaults to the company's own reporting currency, and the response carries the rate that was applied. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "calendarQuarter": 3,
      "calendarYear": 2026,
      "earningsDate": "2026-11-02",
      "earningsTimeOfDay": "21:30:23Z",
      "fiscalQuarter": 4,
      "fiscalYear": 2026,
      "isRestated": true,
      "lastSourceFilingDate": "2026-11-03",
      "lastSourceFilingTimeOfDay": "13:05:15Z",
      "metricValues": {
        "adjusted_capex": {
          "adjusted": false,
          "appliedExchangeRate": 1,
          "currency": "USD",
          "originalCurrency": "USD",
          "originalValue": -9041000000,
          "sources": [
            {
              "document": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/pdf?ticker=AAPL&exchange=NASDAQ",
              "image": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/page/39/image?ticker=AAPL&exchange=NASDAQ",
              "originalSourceUrl": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
              "pageNumber": 39
            }
          ],
          "unit": "Actual",
          "value": -9041000000
        },
        "adjusted_ebit": {
          "adjusted": false,
          "appliedExchangeRate": 1,
          "currency": "USD",
          "originalCurrency": "USD",
          "originalValue": 158063000000,
          "sources": [
            {
              "document": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/pdf?ticker=AAPL&exchange=NASDAQ",
              "image": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/page/35/image?ticker=AAPL&exchange=NASDAQ",
              "originalSourceUrl": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
              "pageNumber": 35
            }
          ],
          "unit": "Actual",
          "value": 158063000000
        },
        "adjusted_ebit_margin": {
          "adjusted": false,
          "currency": "",
          "sources": [],
          "unit": "Actual",
          "value": 0.33
        },
        "adjusted_ebitda": {
          "adjusted": false,
          "appliedExchangeRate": 1,
          "currency": "USD",
          "originalCurrency": "USD",
          "originalValue": 171486000000,
          "sources": [],
          "unit": "Actual",
          "value": 171486000000
        },
        "adjusted_ebitda_margin": {
          "adjusted": false,
          "currency": "",
          "sources": [],
          "unit": "Actual",
          "value": 0.358
        },
        "adjusted_eps": {
          "adjusted": false,
          "appliedExchangeRate": 1,
          "currency": "USD",
          "originalCurrency": "USD",
          "originalValue": 8.98,
          "sources": [],
          "unit": "Per Share",
          "value": 8.98
        },
        "adjusted_free_cash_flow": {
          "adjusted": false,
          "appliedExchangeRate": 1,
          "currency": "USD",
          "originalCurrency": "USD",
          "originalValue": 136056000000,
          "sources": [],
          "unit": "Actual",
          "value": 136056000000
        },
        "adjusted_free_cash_flow_margin": {
          "adjusted": false,
          "currency": "",
          "sources": [],
          "unit": "Actual",
          "value": 0.284
        },
        "adjusted_gross_margin": {
          "adjusted": false,
          "currency": "",
          "sources": [],
          "unit": "Actual",
          "value": 0.488
        },
        "adjusted_gross_profit": {
          "adjusted": false,
          "appliedExchangeRate": 1,
          "currency": "USD",
          "originalCurrency": "USD",
          "originalValue": 233602000000,
          "sources": [
            {
              "document": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/pdf?ticker=AAPL&exchange=NASDAQ",
              "image": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/page/35/image?ticker=AAPL&exchange=NASDAQ",
              "originalSourceUrl": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
              "pageNumber": 35
            }
          ],
          "unit": "Actual",
          "value": 233602000000
        },
        "adjusted_net_income": {
          "adjusted": false,
          "appliedExchangeRate": 1,
          "currency": "USD",
          "originalCurrency": "USD",
          "originalValue": 132175000000,
          "sources": [
            {
              "document": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/pdf?ticker=AAPL&exchange=NASDAQ",
              "image": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/page/35/image?ticker=AAPL&exchange=NASDAQ",
              "originalSourceUrl": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
              "pageNumber": 35
            }
          ],
          "unit": "Actual",
          "value": 132175000000
        },
        "adjusted_net_income_margin": {
          "adjusted": false,
          "currency": "",
          "sources": [],
          "unit": "Actual",
          "value": 0.276
        },
        "adjusted_revenue": {
          "adjusted": false,
          "appliedExchangeRate": 1,
          "currency": "USD",
          "originalCurrency": "USD",
          "originalValue": 478834000000,
          "sources": [
            {
              "document": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/pdf?ticker=AAPL&exchange=NASDAQ",
              "image": "https://api.fiscal.ai/v1/filing/0000320193-26-000026/page/35/image?ticker=AAPL&exchange=NASDAQ",
              "originalSourceUrl": "https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm",
              "pageNumber": 35
            }
          ],
          "unit": "Actual",
          "value": 478834000000
        }
      },
      "periodDuration": "12 Months",
      "periodId": "1_Annual_2026-09-26",
      "periodType": "Annual",
      "reportDate": "2026-09-26"
    }
  ],
  "metrics": [
    {
      "isCurrency": true,
      "isKeyMetric": false,
      "isPerShare": false,
      "metricFormat": "number",
      "metricId": "adjusted_revenue",
      "metricName": "Adjusted Revenue"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].fiscalYear` | The four-digit fiscal year corresponding to the reporting period. |
| `data[].fiscalQuarter` | The numerical fiscal quarter (1 through 4) for the given reporting period. |
| `data[].isRestated` | Boolean flag indicating whether the reported figures for this period have been restated in later filings. |
| `data[].reportDate` | The closing date of the accounting period in YYYY-MM-DD format. |

### Notes

- Metrics represent management-defined non-GAAP adjustments rather than standardized accounting rules; for standardized GAAP statements, use [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement).
- Identify companies using `fscl` to maintain continuity through ticker changes and relistings, or use `companyKey` formatted as exchange and ticker separated by an underscore (for example, `NASDAQ_AAPL`).
- `periodType` accepts comma-separated values such as `annual`, `quarterly`, `semi-annual`, `ltm`, `ytd`, or `latest`, and defaults to `annual` when omitted.
- Ratios and margin metrics (such as `adjusted_ebit_margin`) leave the `currency` string empty and carry no source filing citations.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-adjusted-metrics.json`](../../../catalog/models/fiscal-ai/financials-adjusted-metrics.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-adjusted-metrics
