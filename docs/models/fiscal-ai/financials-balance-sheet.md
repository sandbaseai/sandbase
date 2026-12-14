# Fiscal.ai Financials Balance Sheet API: pricing, parameters and code examples

`fiscal-ai/financials-balance-sheet` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "fiscal-ai/financials-balance-sheet"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-balance-sheet', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-balance-sheet", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-balance-sheet", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-balance-sheet` with the body above minus `model`.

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

Returns standardized balance sheet financial statements mapped onto a consistent schema across companies. Requests require an identifier such as `companyKey`, `ticker` with `exchange`, or the stable `fscl` identifier. Each period includes both the standardized metric values and the exact as-reported line items used to derive them.

### Use cases

- Compare assets, liabilities, and debt levels across multiple companies on a common reporting taxonomy.
- Screen for companies based on balance sheet health, working capital, or leverage metrics.
- Audit standardized financial figures back to original source SEC filing pages and line items.
- Track restated balance sheet figures across reporting periods using the latest filing data.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-balance-sheet" \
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
        "balance_sheet_accounts_payable": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 82252000000
        },
        "balance_sheet_accounts_receivable": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 43817000000
        },
        "balance_sheet_accumulated_other_comprehensive_income": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": -6422000000
        },
        "balance_sheet_cash_and_cash_equivalents": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 36305000000
        },
        "balance_sheet_common_stock": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 104815000000
        },
        "balance_sheet_current_portion_of_long_term_debt": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 9906000000
        },
        "balance_sheet_inventories": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 14541000000
        },
        "balance_sheet_long_term_debt": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 68208000000
        },
        "balance_sheet_long_term_investments": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 80213000000
        },
        "balance_sheet_net_intangible_assets": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 20278000000
        },
        "balance_sheet_net_property_plant_and_equipment": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 52084000000
        },
        "balance_sheet_other_current_assets": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 18881000000
        },
        "balance_sheet_other_current_liabilities": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 66124000000
        },
        "balance_sheet_other_long_term_assets": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 78116000000
        },
        "balance_sheet_other_long_term_liabilities": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 54332000000
        },
        "balance_sheet_other_receivables": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 39896000000
        },
        "balance_sheet_retained_earnings": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 13700000000
        },
        "balance_sheet_short_term_debt": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 1997000000
        },
        "balance_sheet_short_term_investments": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "composite",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 20417000000
        },
        "balance_sheet_total_assets": {
          "asReportedValues": [
            "..."
          ],
          "calcType": "reported",
          "currency": "USD",
          "isCalculated": false,
          "mappingType": "direct",
          "originalCurrency": "USD",
          "unit": "M",
          "value": 404548000000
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
          "asReportedMetricId": "1_BS_31501",
          "headers": [
            "Assets"
          ],
          "isCurrency": true,
          "isKeyMetric": false,
          "isPerShare": false,
          "isPointInTime": true,
          "metricFormat": "number",
          "metricName": "Cash and cash equivalents",
          "operation": "+"
        }
      ],
      "headers": [
        "Assets"
      ],
      "isCurrency": true,
      "isPointInTime": true,
      "isTotal": false,
      "metricFormat": "number",
      "metricName": "Cash and Cash Equivalents",
      "standardizedMetricId": "balance_sheet_cash_and_cash_equivalents"
    }
  ],
  "reportingTemplate": "Standard"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].calendarYear` | Calendar year corresponding to the financial reporting period as an integer. |
| `data[].isRestated` | Boolean flag indicating whether the financial period figures were restated in a subsequent filing. |
| `data[].lastSourceFilingDate` | Date of the most recent filing from which the period's figures were retrieved, formatted as YYYY-MM-DD. |
| `data[].metricsValues` | Object mapping standardized balance sheet metric IDs to their calculated values and reporting provenance. |
| `data[].metricsValues.balance_sheet_accounts_payable.value` | Standardized monetary value for the metric in the reported unit, represented as a numeric scalar. |
| `data[].metricsValues.balance_sheet_accounts_payable.mappingType` | Classification of the mapping method used to construct the standardized metric, such as 'composite' or 'direct'. |
| `data[].metricsValues.balance_sheet_accounts_payable.asReportedValues[].metricName` | Original line-item description as reported in the company's source filing. |
| `data[].metricsValues.balance_sheet_accounts_payable.asReportedValues[].sources[].originalSourceUrl` | Direct URL link to the official regulatory filing where the raw line item was disclosed. |

### Notes

- Data reflects the latest figures on file rather than point-in-time snapshots; restated periods are flagged with `isRestated: true` and reference the update date via `lastSourceFilingDate`.
- Specify period types with `periodType` (such as `annual`, `quarterly`, or `ltm`), which defaults to `annual` when omitted.
- If unstandardized balance sheet disclosures are needed directly, refer to [fiscal-ai/financials-balance-sheet-as-reported](/apis/fiscal-ai/financials-balance-sheet-as-reported), or inspect income statements using [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.002 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-balance-sheet.json`](../../../catalog/models/fiscal-ai/financials-balance-sheet.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-balance-sheet
