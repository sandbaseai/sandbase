# Fiscal.ai Financials Balance Sheet As Reported API: pricing, parameters and code examples

`fiscal-ai/financials-balance-sheet-as-reported` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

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
  -d '{"model": "fiscal-ai/financials-balance-sheet-as-reported"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/financials-balance-sheet-as-reported', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/financials-balance-sheet-as-reported", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/financials-balance-sheet-as-reported", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/financials-balance-sheet-as-reported` with the body above minus `model`.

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

Returns raw balance sheet items exactly as reported by a company in its financial filings, keyed to internal metric IDs alongside filing source links. It requires an identifier such as `companyKey`, `ticker` with `exchange`, `fscl`, or `cik`, with optional filters for `periodType` and `currency`.

### Use cases

- Auditing balance sheet disclosures against the specific page and document image from an SEC filing.
- Extracting company-specific balance sheet line items that standardized templates omit or aggregate.
- Detecting restatements across historical balance sheets using reporting flags and source filing dates.
- Automating financial modeling pipelines where exact as-reported line item taxonomy is required.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/financials-balance-sheet-as-reported" \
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
        "1_BS_10353": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 169915000000
        },
        "1_BS_11047": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 14541000000
        },
        "1_BS_11695": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 52084000000
        },
        "1_BS_13502": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 13700000000
        },
        "1_BS_14281": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 78116000000
        },
        "1_BS_19766": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 292455000000
        },
        "1_BS_20247": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 9636000000
        },
        "1_BS_20442": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 230691000000
        },
        "1_BS_21720": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 66124000000
        },
        "1_BS_26159": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 39896000000
        },
        "1_BS_27241": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 20417000000
        },
        "1_BS_31501": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 36305000000
        },
        "1_BS_33525": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 112093000000
        },
        "1_BS_33907": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 404548000000
        },
        "1_BS_38895": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 173857000000
        },
        "1_BS_49242": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 54332000000
        },
        "1_BS_50514": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 122540000000
        },
        "1_BS_52899": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 43817000000
        },
        "1_BS_53728": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": -6422000000
        },
        "1_BS_63412": {
          "currency": "USD",
          "isCalculated": false,
          "sources": [
            "..."
          ],
          "unit": "M",
          "value": 82252000000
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
      "asReportedMetricId": "1_BS_31501",
      "headers": [
        "Assets"
      ],
      "isCurrency": true,
      "isKeyMetric": false,
      "isPerShare": false,
      "isPointInTime": true,
      "metricFormat": "number",
      "metricName": "Cash and cash equivalents"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].calendarYear` | The four-digit calendar year corresponding to the reporting period. |
| `data[].fiscalQuarter` | The fiscal quarter number (1 through 4) for the reported balance sheet. |
| `data[].isRestated` | A boolean indicating whether the reported figures reflect a restatement in a subsequent filing. |
| `data[].lastSourceFilingDate` | The date (YYYY-MM-DD) of the most recent filing from which these figures were extracted. |

### Notes

- Values represent the latest on file rather than point-in-time snapshots, so restated values overwrite original values.
- Line items use company-specific disclosures rather than standardized taxonomies; use [fiscal-ai/financials-balance-sheet](/apis/fiscal-ai/financials-balance-sheet) when cross-company comparability is required.
- Identify companies using `fscl` across ticker or exchange changes, or use `companyKey` formatted as `EXCHANGE_TICKER`.
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/financials-balance-sheet-as-reported.json`](../../../catalog/models/fiscal-ai/financials-balance-sheet-as-reported.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/financials-balance-sheet-as-reported
