# Fiscal.ai Financials Cash Flow Statement API: pricing, parameters and code examples

`fiscal-ai/financials-cash-flow-statement` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.002 per call · **Modes:** sync

Call when comparing companies, screening, or computing anything that has to mean the same thing across two filers.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.002)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/financials-cash-flow-statement"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-cash-flow-statement', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-cash-flow-statement", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-cash-flow-statement", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-cash-flow-statement` with the body above minus `model`.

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
| `includeReportingTemplates` | boolean |  | Include which reporting templates each standardized metric belongs to.  |
| `includeMappingAlternatives` | boolean |  | Include the alternative as-reported line items that could have mapped to each standardized metric, which is how a mapping decision is audited.  |

## Details

This API returns cash flow statement data mapped onto a standardized schema covering operating, investing, and financing activities. Requests require a company identifier such as companyKey, ticker with exchange, cik, or fscl. You can optionally filter by period type, convert reported figures to another currency, and include mapping audit details.

### Use cases

- Compare operating, investing, and financing cash flows directly across multiple reporting companies.
- Screen for companies generating consistent positive free cash flow across historical annual or quarterly periods.
- Audit standardized cash flow calculations by inspecting the as-reported filing line items behind each metric.
- Identify retrospective revisions in cash flow line items using the period restatement flag.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-cash-flow-statement" \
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
| `includeReportingTemplates` | boolean | No | Include which reporting templates each standardized metric belongs to. |
| `includeMappingAlternatives` | boolean | No | Include the alternative as-reported line items that could have mapped to each standardized metric, which is how a mapping decision is audited. |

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
      "metricsValues": {
        "cash_flow_statement_cash_from_financing_activities": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -127446000000
        },
        "cash_flow_statement_cash_from_investing_activities": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -17280000000
        },
        "cash_flow_statement_cash_from_operating_activities": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 145097000000
        },
        "cash_flow_statement_changes_in_accounts_payable": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 12171000000
        },
        "cash_flow_statement_changes_in_inventories": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -8905000000
        },
        "cash_flow_statement_changes_in_other_operating_activities": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "derived_lineitem",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -7414000000
        },
        "cash_flow_statement_changes_in_trade_receivables": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "derived_lineitem",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -10710000000
        },
        "cash_flow_statement_common_share_dividends_paid": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -15721000000
        },
        "cash_flow_statement_depreciation_and_amortization": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 13423000000
        },
        "cash_flow_statement_increase_or_decrease_in_cash_cash_equivalents_and_restricted_cash": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 371000000
        },
        "cash_flow_statement_issuance_of_long_term_debt": {
          "asReportedValues": [],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "nilEvidence": "dash",
          "originalCurrency": "USD",
          "value": 0
        },
        "cash_flow_statement_issuance_of_preferred_shares": {
          "asReportedValues": [],
          "calcType": "derived_lineitem",
          "currency": "USD",
          "isCalculated": false,
          "nilEvidence": "absent",
          "originalCurrency": "USD",
          "value": 0
        },
        "cash_flow_statement_issuance_of_short_term_debt": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -5911000000
        },
        "cash_flow_statement_net_income": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 132175000000
        },
        "cash_flow_statement_net_issuance_or_repayments_of_long_term_debt": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "total",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -12396000000
        },
        "cash_flow_statement_net_issuance_or_repayments_of_short_term_debt": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "total",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -5911000000
        },
        "cash_flow_statement_net_issuance_or_repurchases_of_common_shares": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "derived_lineitem",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "total",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -93183000000
        },
        "cash_flow_statement_net_issuance_or_repurchases_of_preferred_shares": {
          "asReportedValues": [],
          "calcType": "derived_lineitem",
          "currency": "USD",
          "isCalculated": false,
          "nilEvidence": "absent",
          "originalCurrency": "USD",
          "value": 0
        },
        "cash_flow_statement_other_adjustments": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 568000000
        },
        "cash_flow_statement_other_financing_activities": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -235000000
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
      "asReportedMetrics": [
        {
          "asReportedMetricId": "1_CF_81363",
          "headers": [
            "Operating Activities"
          ],
          "isCurrency": true,
          "isKeyMetric": true,
          "isPerShare": false,
          "isPointInTime": false,
          "metricFormat": "number",
          "metricName": "Net income",
          "operation": "+"
        }
      ],
      "headers": [
        "Operating Activities"
      ],
      "isCurrency": true,
      "isPointInTime": false,
      "isTotal": false,
      "metricFormat": "number",
      "metricName": "Net Income",
      "standardizedMetricId": "cash_flow_statement_net_income"
    }
  ],
  "reportingTemplate": "Standard"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].fiscalYear` | The fiscal reporting year as an integer, such as 2026. |
| `data[].isRestated` | Boolean flag indicating whether the figures for this period were revised in a subsequent filing. |
| `data[].lastSourceFilingDate` | The ISO 8601 calendar date (YYYY-MM-DD) of the filing from which this period's numbers were last sourced. |

### Notes

- Companies can be identified using companyKey (e.g., NASDAQ_AAPL), ticker combined with exchange, SEC cik, or fscl.
- Data reflects the latest figures on file rather than point-in-time snapshots; when later filings revise historical numbers, the restated amounts are returned.
- For unmapped statements preserving original presentation structures, call [fiscal-ai/financials-cash-flow-statement-as-reported](/apis/fiscal-ai/financials-cash-flow-statement-as-reported).
- To retrieve companion standardized statements for the same filing periods, use [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement) and [fiscal-ai/financials-balance-sheet](/apis/fiscal-ai/financials-balance-sheet).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-cash-flow-statement.json`](../../../catalog/models/fiscal-ai/financials-cash-flow-statement.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-cash-flow-statement
