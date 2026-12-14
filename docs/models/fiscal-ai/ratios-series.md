# Fiscal.ai Ratios Series API: pricing, parameters and code examples

`fiscal-ai/ratios-series` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call for valuation, margin and leverage ratios already computed against the reported statements, rather than recomputing them from financials and risking a different denominator.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ratios-series"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ratios-series', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ratios-series", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ratios-series", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ratios-series` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `ratioId` | string |  | Restrict to one ratio by id. Omit for every supported ratio. Ids come from metrics/ratios-list.  |
| `currency` | string |  | ISO 4217 code to convert into, for example USD or EUR. Defaults to the company's own reporting currency, and the response carries the rate that was applied.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |
| `periodType` | string |  | Comma-separated period filter: annual, quarterly, semi-annual, ltm, ytd, latest. Defaults to annual.  |

## Details

The Fiscal.ai Ratios Series API returns calculated financial, valuation, margin, and leverage ratios for a specified company across historical reporting periods. Requests require a company identifier such as `companyKey`, `fscl`, or a ticker-exchange pair. Results can be filtered by reporting period type and specific ratio identifiers, with optional currency conversion.

### Use cases

- Pull historical valuation metrics like EV/EBITDA and Price-to-Earnings without manually calculating ratios from raw financial statements.
- Evaluate capital allocation and shareholder returns through metrics such as dividend yield, buyback yield, and debt paydown yield.
- Analyze profitability and operating efficiency over time using standardized gross, operating, and free cash flow margins.
- Track multi-year compound annual growth rates (CAGR) for revenues, earnings, and balance sheet accounts across filing periods.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ratios-series" \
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
| `ratioId` | string | No | Restrict to one ratio by id. Omit for every supported ratio. Ids come from metrics/ratios-list. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "calendarQuarter": 3,
      "calendarYear": 2026,
      "fiscalQuarter": 4,
      "fiscalYear": 2026,
      "metricValues": {
        "calculated_book_value": 112093000000,
        "calculated_dividend_yield": 0.00310787,
        "calculated_dividends_per_share": 1.06,
        "calculated_ebitda": 171486000000,
        "calculated_fcf": 136056000000,
        "calculated_forward_dividend_yield": 0.00316651,
        "calculated_forward_dividends_per_share": 1.08,
        "calculated_implied_market_cap": 4956517577130,
        "calculated_levered_free_cash_flow": 117749000000,
        "calculated_market_cap": 4956517577130,
        "calculated_net_change_in_cash": 371000000,
        "calculated_net_current_asset_value": -118598000000,
        "calculated_net_debt": 23389000000,
        "calculated_nopat": 131200518881,
        "calculated_peg_ratio": 1.86407,
        "calculated_tangible_book_value": 91815000000,
        "calculated_tev": 4979906577130,
        "calculated_total_debt": 80111000000,
        "calculated_total_dividend_yield": 0.00310787,
        "calculated_total_dividends_per_share": 1.06,
        "calculated_unlevered_free_cash_flow": 136056000000,
        "company_data_total_employees": 167000,
        "growth_accounts_receivable_10y_cagr": 0.107708,
        "growth_accounts_receivable_1y": 0.101566,
        "growth_accounts_receivable_3y_cagr": 0.140865,
        "growth_accounts_receivable_5y_cagr": 0.107669,
        "growth_capital_expenditures_10y_cagr": -0.0336707,
        "growth_capital_expenditures_1y": -0.28895,
        "growth_capital_expenditures_3y_cagr": -0.0621173,
        "growth_capital_expenditures_5y_cagr": -0.0399449,
        "growth_cash_from_operations_10y_cagr": 0.0815827,
        "growth_cash_from_operations_1y": 0.301528,
        "growth_cash_from_operations_3y_cagr": 0.0949032,
        "growth_cash_from_operations_5y_cagr": 0.0687922,
        "growth_common_equity_10y_cagr": -0.0133742,
        "growth_common_equity_1y": 0.520256,
        "growth_common_equity_3y_cagr": 0.217274,
        "growth_common_equity_5y_cagr": 0.121821,
        "growth_diluted_eps_10y_cagr": 0.15764,
        "growth_diluted_eps_1y": 0.203753
      },
      "periodDuration": "12 Months",
      "periodId": "1_Annual_2026-09-26",
      "periodType": "Annual",
      "reportDate": "2026-09-26",
      "reportingCurrency": {
        "appliedExchangeRate": 1,
        "currency": "USD",
        "originalCurrency": "USD"
      },
      "tradingCurrency": {
        "appliedExchangeRate": 1,
        "currency": "USD",
        "originalCurrency": "USD"
      }
    }
  ],
  "metrics": [
    {
      "category": "Valuation",
      "hasDailyData": true,
      "isCurrency": true,
      "metricFormat": "ratio",
      "metricName": "Stock Price",
      "ratioId": "market_data_share_price"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].fiscalYear` | The four-digit fiscal year associated with the reporting period, represented as an integer. |
| `data[].fiscalQuarter` | The fiscal quarter number (1 through 4) for the reporting period, represented as an integer. |
| `data[].periodType` | The type of reporting period for the entry, such as Annual or Quarterly. |
| `data[].periodId` | Unique string identifier for the specific reporting period, combining index, type, and ending date. |
| `data[].reportDate` | The period end date in ISO 8601 YYYY-MM-DD format. |
| `data[].metricValues.calculated_market_cap` | Calculated total market capitalization of the company at the period close, expressed as an integer in the reporting currency. |
| `data[].metricValues.growth_revenue_1y` | One-year revenue growth rate, represented as a decimal fraction. |
| `data[].metricValues.ratio_current_ratio` | The ratio of total current assets to total current liabilities, expressed as a decimal number. |
| `data[].metricValues.ratio_return_on_equity` | Return on equity calculated for the period, expressed as a decimal fraction. |
| `data[].metricValues.market_data_share_price` | Share price at the close of the reporting period, expressed as a decimal in the reporting currency. |

### Notes

- To look up valid identifier strings for filtering via the `ratioId` parameter, use the [fiscal-ai/metrics-ratios-list](/apis/fiscal-ai/metrics-ratios-list) endpoint.
- When identifying companies by ticker symbol, the `exchange` parameter must be provided to resolve ambiguous listings; otherwise, use `companyKey` (e.g., `NASDAQ_AAPL`) or the stable `fscl` identifier.
- The `periodType` parameter accepts a comma-separated list including `annual`, `quarterly`, `semi-annual`, `ltm`, `ytd`, and `latest`, defaulting to `annual` if omitted.
- For point-in-time valuation multiples updated between quarterly filings, query [fiscal-ai/ratios-daily](/apis/fiscal-ai/ratios-daily).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ratios-series.json`](../../../catalog/models/fiscal-ai/ratios-series.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ratios-series
