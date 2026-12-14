# Fiscal.ai Financials Cash Flow Statement As Reported API: pricing, parameters and code examples

`fiscal-ai/financials-cash-flow-statement-as-reported` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Call when fidelity to the filing matters more than comparability: the labels and groupings are the company's own, so two companies cannot be lined up against each other.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/financials-cash-flow-statement-as-reported"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-cash-flow-statement-as-reported', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-cash-flow-statement-as-reported", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-cash-flow-statement-as-reported", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-cash-flow-statement-as-reported` with the body above minus `model`.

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

Returns cash flow statement line items as reported in company filings, preserving the original labels, groupings, and structures for operating, investing, and financing activities. Requests require a company identifier such as `companyKey`, `ticker` with `exchange`, `cik`, or `fscl`. Responses include direct links to the source filing pages and indicate whether reported periods have been restated.

### Use cases

- Verify cash flow statement disclosures against source regulatory filing documents and page images.
- Examine custom or non-standard cash flow line items specific to a single reporting company.
- Audit restatements across historical periods by tracking filing dates and restatement flags.
- Retrieve unstandardized cash flow figures converted into a target currency using the reported exchange rate.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-cash-flow-statement-as-reported" \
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
      "metricsValues": {
        "1_CF_13178": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 12171000000
        },
        "1_CF_22021": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -17280000000
        },
        "1_CF_28706": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -86390000000
        },
        "1_CF_31534": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -12396000000
        },
        "1_CF_40173": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 34815000000
        },
        "1_CF_40384": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -5911000000
        },
        "1_CF_42801": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": null
        },
        "1_CF_49123": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -235000000
        },
        "1_CF_50195": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 145097000000
        },
        "1_CF_54253": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -127446000000
        },
        "1_CF_61696": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -15721000000
        },
        "1_CF_67070": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 14280000000
        },
        "1_CF_69039": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -9041000000
        },
        "1_CF_70861": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -54945000000
        },
        "1_CF_72295": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 13789000000
        },
        "1_CF_74194": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -21117000000
        },
        "1_CF_77721": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 35934000000
        },
        "1_CF_78156": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 13703000000
        },
        "1_CF_80839": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -6716000000
        },
        "1_CF_81363": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 132175000000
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
      "asReportedMetricId": "1_CF_77721",
      "headers": [],
      "isCurrency": true,
      "isKeyMetric": true,
      "isPerShare": false,
      "isPointInTime": true,
      "metricFormat": "number",
      "metricName": "Cash, cash equivalents, and restricted cash and cash equivalents, beginning balances"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].fiscalYear` | The fiscal year associated with the reported financial period, formatted as an integer. |
| `data[].fiscalQuarter` | The fiscal quarter number for the reported period, ranging from 1 to 4. |
| `data[].isRestated` | Boolean flag indicating whether the reported figures for this period reflect a subsequent restatement. |
| `data[].lastSourceFilingDate` | The filing date of the latest document from which these period metrics were sourced, formatted as YYYY-MM-DD. |
| `data[].metricsValues` | Map of metric values for the period, keyed by unique metric identifier strings. |

### Notes

- Because reported labels and groupings vary by company, values are not cross-comparable; use [fiscal-ai/financials-cash-flow-statement](/apis/fiscal-ai/financials-cash-flow-statement) when comparing across companies.
- Data reflects the latest reported figures on file rather than point-in-time snapshots, with restatements denoted by the `isRestated` boolean and `lastSourceFilingDate`.
- The `periodType` parameter accepts a comma-separated list including annual, quarterly, semi-annual, ltm, ytd, or latest, defaulting to annual.
- To look up the matching balance sheet or income statement disclosures as filed, use [fiscal-ai/financials-balance-sheet-as-reported](/apis/fiscal-ai/financials-balance-sheet-as-reported) and [fiscal-ai/financials-income-statement-as-reported](/apis/fiscal-ai/financials-income-statement-as-reported).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-cash-flow-statement-as-reported.json`](../../../catalog/models/fiscal-ai/financials-cash-flow-statement-as-reported.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-cash-flow-statement-as-reported
