# Fiscal.ai Company Segments and Kpis API: pricing, parameters and code examples

`fiscal-ai/company-segments-and-kpis` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.06 per call · **Modes:** sync

Call for the numbers a business is actually run on - segment revenue, units, subscribers - which never reach the three statements.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.06)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/company-segments-and-kpis"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/company-segments-and-kpis', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/company-segments-and-kpis", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/company-segments-and-kpis", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/company-segments-and-kpis` with the body above minus `model`.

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

Returns operational KPIs and segment-level financial breakdowns disclosed by a company, including product lines, geographic revenue, and non-financial metrics. The endpoint requires at least one company identifier, such as `companyKey`, `ticker` combined with `exchange`, or the persistent identifier `fscl`.

### Use cases

- Track product-line revenue splits, such as iPhone versus Mac sales, across reporting years.
- Analyze geographical revenue exposure across regions like the Americas, Europe, and Greater China.
- Evaluate segment-level gross profitability alongside corporate-level earnings.
- Extract operational metrics and unit volumes not presented on primary financial statements.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/company-segments-and-kpis" \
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
  "currency": "USD",
  "data": [
    {
      "calendarQuarter": 3,
      "calendarYear": 2026,
      "fiscalQuarter": 4,
      "fiscalYear": 2026,
      "metricsValues": {
        "1_KPIS_10971": 18386000000,
        "1_KPIS_17548": 127604000000,
        "1_KPIS_32332": 30908000000,
        "1_KPIS_33538": 355533000000,
        "1_KPIS_37776": 27929000000,
        "1_KPIS_41386": 35326000000,
        "1_KPIS_47194": 198083000000,
        "1_KPIS_57869": 58098000000,
        "1_KPIS_63603": 254098000000,
        "1_KPIS_67297": 82378000000,
        "1_KPIS_68950": 93943000000,
        "1_KPIS_70459": 139659000000,
        "1_KPIS_75561": 123301000000,
        "1_KPIS_76957": 37929000000,
        "1_KPIS_77230": 86008000000,
        "1_KPIS_80296": 39861000000,
        "1_KPIS_89488": 35577000000,
        "1_KPIS_89945": 14650000000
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
      "isDiscontinued": {
        "Annual": false,
        "LTM": false,
        "Quarterly": false,
        "Semi-Annual": true
      },
      "isImportant": true,
      "metricFormat": "number",
      "metricId": "1_KPIS_63603",
      "metricName": "iPhone Revenue",
      "metricType": "Segment"
    }
  ],
  "reportingCurrency": "USD",
  "segmentGroups": [
    {
      "metrics": [
        {
          "isRollup": false,
          "metricId": "1_KPIS_63603",
          "metricName": "iPhone Revenue",
          "rollupMetrics": []
        }
      ],
      "title": "Revenue"
    }
  ],
  "updatedAt": "2026-11-03T15:57:35.155Z"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `currency` | The ISO 4217 currency code applied to the financial values in the response. |
| `data[].fiscalYear` | The four-digit fiscal year corresponding to the reporting period. |
| `data[].reportDate` | The end date of the reporting period formatted as YYYY-MM-DD. |
| `data[].metricsValues` | A key-value map linking internal metric IDs to their numeric values for the period. |
| `metrics[].metricId` | The unique identifier for a metric, corresponding to the keys in `data[].metricsValues`. |
| `metrics[].metricName` | The plain-text label describing the segment or KPI, such as 'iPhone Revenue'. |
| `metrics[].isDiscontinued` | A map of reporting period frequencies indicating whether the metric is no longer reported. |
| `segmentGroups[].title` | The category name grouping related segment metrics together, such as 'Revenue by Geography'. |
| `segmentGroups[].metrics[].metricId` | The metric identifier assigned to a specific segment group. |
| `updatedAt` | The ISO 8601 timestamp indicating when the segment and KPI dataset was last updated. |

### Notes

- Identifier support includes `companyKey` (exchange and ticker formatted as `NASDAQ_AAPL`), `fscl`, CIK, or standard security codes like ISIN, FIGI, and CUSIP.
- Metric values in `data[].metricsValues` are indexed by internal IDs that map to names and metadata defined in the `metrics` and `segmentGroups` arrays.
- Data coverage is narrower than standard financial statements and varies depending on individual corporate disclosure practices.
- To retrieve core statement-level line items instead of segment breakdowns, use [fiscal-ai/financials-income-statement](/apis/fiscal-ai/financials-income-statement).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.06 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/company-segments-and-kpis.json`](../../../catalog/models/fiscal-ai/company-segments-and-kpis.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/company-segments-and-kpis
