# Fiscal.ai Financials Income Statement As Reported API: pricing, parameters and code examples

`fiscal-ai/financials-income-statement-as-reported` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "fiscal-ai/financials-income-statement-as-reported"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-income-statement-as-reported', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-income-statement-as-reported", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-income-statement-as-reported", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-income-statement-as-reported` with the body above minus `model`.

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

Returns income statement line items exactly as reported by a company, using its native labels and accounting structures rather than standardized metrics. Requests require a company identifier such as `fscl`, `companyKey`, or a `ticker` and `exchange` pair, along with optional filters for period type and reporting currency. Values link directly to source filing pages and represent the latest disclosures on record, reflecting any subsequent restatements.

### Use cases

- Audit specific reported earnings and revenue figures directly against SEC filing source pages.
- Extract bespoke or company-specific revenue breakdowns that are not captured in standardized financial statements.
- Track historical financial statement restatements by monitoring changes across subsequent filing dates.
- Display authentic, original filing figures within investor research interfaces alongside direct links to filing PDFs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-income-statement-as-reported" \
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
        "1_IS_12046": {
          "currency": null,
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "K",
          "value": 14720306000
        },
        "1_IS_21565": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 159237000000
        },
        "1_IS_25614": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 158063000000
        },
        "1_IS_36079": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 27062000000
        },
        "1_IS_42515": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 355533000000
        },
        "1_IS_43183": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 478834000000
        },
        "1_IS_46304": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 75539000000
        },
        "1_IS_49076": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 29774000000
        },
        "1_IS_51012": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 245232000000
        },
        "1_IS_56236": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 1174000000
        },
        "1_IS_78348": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 132175000000
        },
        "1_IS_81464": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 233602000000
        },
        "1_IS_88451": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 123301000000
        },
        "1_IS_88573": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 215874000000
        },
        "1_IS_88666": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "Per Share",
          "value": 8.98
        },
        "1_IS_90282": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "Per Share",
          "value": 9.01
        },
        "1_IS_93589": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 45765000000
        },
        "1_IS_97394": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 29358000000
        },
        "1_IS_97474": {
          "currency": null,
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "K",
          "value": 14661935000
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
      "asReportedMetricId": "1_IS_42515",
      "headers": [
        "Net Sales"
      ],
      "isCurrency": true,
      "isKeyMetric": false,
      "isPerShare": false,
      "isPointInTime": false,
      "metricFormat": "number",
      "metricName": "Products"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].calendarYear` | The four-digit calendar year corresponding to the financial reporting period. |
| `data[].fiscalQuarter` | The company's fiscal quarter number (1 through 4) for the reported period. |
| `data[].isRestated` | A boolean indicating whether the reported figures for this period were restated in a subsequent filing. |
| `data[].lastSourceFilingDate` | The filing date in YYYY-MM-DD format of the latest document used to source the period's data. |

### Notes

- Because reporting labels and groupings are defined by each company, these metrics cannot be compared across different companies; use [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement) for standardized metrics.
- The API returns the latest figures on file rather than point-in-time snapshots; restated periods are marked with `isRestated: true` and reference the update date in `lastSourceFilingDate`.
- Metric values inside `metricsValues` are keyed by internal metric identifiers and are designed to be paired with the vendor's dictionary to resolve line item labels.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-income-statement-as-reported.json`](../../../catalog/models/fiscal-ai/financials-income-statement-as-reported.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-income-statement-as-reported
