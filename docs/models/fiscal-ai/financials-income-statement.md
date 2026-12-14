# Fiscal.ai Financials Income Statement API: pricing, parameters and code examples

`fiscal-ai/financials-income-statement` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "fiscal-ai/financials-income-statement"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-income-statement', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-income-statement", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-income-statement", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-income-statement` with the body above minus `model`.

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

Returns standardized income statement metrics mapped across reporting periods to enable direct comparisons between companies. Requests require a company identifier such as `fscl`, `companyKey`, or a `ticker` paired with `exchange`. The payload includes normalized figures alongside the specific as-reported line items and filing citations that generated them.

### Use cases

- Normalize revenue, gross profit, and operating income across peer companies for cross-sectional screening.
- Audit standardized metrics back to original SEC EDGAR filings and line-item pages.
- Track restatements across historical quarters by monitoring filing dates and restatement flags.
- Convert historical income statement metrics into a uniform target currency for global portfolio analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-income-statement" \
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
        "income_statement_basic_eps": {
          "asReportedValues": [],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "originalCurrency": "USD",
          "value": 9.01
        },
        "income_statement_basic_weighted_average_shares_outstanding": {
          "asReportedValues": [],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "originalCurrency": "USD",
          "value": 14661935000
        },
        "income_statement_consolidated_net_income": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_78348",
              "currency": "USD",
              "headers": [],
              "isCalculated": false,
              "metricName": "Net income",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 132175000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 132175000000
        },
        "income_statement_cost_of_sales": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_51012",
              "currency": "USD",
              "headers": [
                "Cost of Sales"
              ],
              "isCalculated": false,
              "metricName": "Total cost of sales",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 245232000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 245232000000
        },
        "income_statement_diluted_eps": {
          "asReportedValues": [],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "originalCurrency": "USD",
          "value": 8.98
        },
        "income_statement_diluted_weighted_average_shares_outstanding": {
          "asReportedValues": [],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "originalCurrency": "USD",
          "value": 14720306000
        },
        "income_statement_gross_profit": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_81464",
              "currency": "USD",
              "headers": [],
              "isCalculated": false,
              "metricName": "Gross margin",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 233602000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 233602000000
        },
        "income_statement_income_before_provision_for_income_taxes": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_21565",
              "currency": "USD",
              "headers": [],
              "isCalculated": false,
              "metricName": "Income before provision for income taxes",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 159237000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 159237000000
        },
        "income_statement_net_income_attributable_to_common_shareholders": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_78348",
              "currency": "USD",
              "headers": [],
              "isCalculated": false,
              "metricName": "Net income",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 132175000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 132175000000
        },
        "income_statement_non_operating_income": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_56236",
              "currency": "USD",
              "headers": [],
              "isCalculated": false,
              "metricName": "Other income, net",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 1174000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 1174000000
        },
        "income_statement_non_operating_income_or_expense": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_56236",
              "currency": "USD",
              "headers": [],
              "isCalculated": false,
              "metricName": "Other income, net",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 1174000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "total",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 1174000000
        },
        "income_statement_operating_profit": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_25614",
              "currency": "USD",
              "headers": [],
              "isCalculated": false,
              "metricName": "Operating income",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 158063000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 158063000000
        },
        "income_statement_provision_for_income_taxes": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_36079",
              "currency": "USD",
              "headers": [],
              "isCalculated": false,
              "metricName": "Provision for income taxes",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 27062000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 27062000000
        },
        "income_statement_research_and_development_expenses": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_93589",
              "currency": "USD",
              "headers": [
                "Operating Expenses"
              ],
              "isCalculated": false,
              "metricName": "Research and development",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 45765000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 45765000000
        },
        "income_statement_selling_general_and_administrative_expenses": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_49076",
              "currency": "USD",
              "headers": [
                "Operating Expenses"
              ],
              "isCalculated": false,
              "metricName": "Selling, general and administrative",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 29774000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 29774000000
        },
        "income_statement_total_revenues": {
          "asReportedValues": [
            {
              "asReportedMetricId": "1_IS_43183",
              "currency": "USD",
              "headers": [
                "Net Sales"
              ],
              "isCalculated": false,
              "metricName": "Total net sales",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "M",
              "value": 478834000000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 478834000000
        },
        "shares_outstanding": {
          "asReportedValues": [
            {
              "asReportedMetricId": "shares_outstanding",
              "currency": null,
              "headers": [],
              "isCalculated": false,
              "metricName": "Shares Outstanding",
              "operation": "+",
              "sources": [
                "..."
              ],
              "unit": "Actual",
              "value": 14532259000
            }
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "Actual",
          "value": 14532259000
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
          "asReportedMetricId": "1_IS_42515",
          "headers": [
            "Net Sales"
          ],
          "isCurrency": true,
          "isKeyMetric": false,
          "isPerShare": false,
          "isPointInTime": false,
          "metricFormat": "number",
          "metricName": "Products",
          "operation": "+"
        }
      ],
      "headers": [],
      "isCurrency": true,
      "isPointInTime": false,
      "isTotal": false,
      "metricFormat": "number",
      "metricName": "Total Revenues",
      "standardizedMetricId": "income_statement_total_revenues"
    }
  ],
  "reportingTemplate": "Standard"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].fiscalYear` | The fiscal year for the reported financial period as an integer. |
| `data[].fiscalQuarter` | The fiscal quarter corresponding to the figures, represented as an integer from 1 to 4. |
| `data[].isRestated` | A boolean indicating whether the reported values for this period reflect a subsequent restatement. |
| `data[].lastSourceFilingDate` | The ISO 8601 date of the filing from which the metric values were most recently retrieved. |

### Notes

- Data always reflects the latest available figures on file rather than point-in-time snapshots; check `isRestated` and `lastSourceFilingDate` to identify amended periods.
- To trace line items without standardized mappings, query [fiscal-ai/financials-income-statement-as-reported](/apis/fiscal-ai/financials-income-statement-as-reported).
- Company identification supports multiple standards, but `fscl` is the only persistent identifier that survives ticker changes and corporate actions.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-income-statement.json`](../../../catalog/models/fiscal-ai/financials-income-statement.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-income-statement
