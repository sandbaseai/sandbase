# Fiscal.ai Ownership Institutional Holders API: pricing, parameters and code examples

`fiscal-ai/ownership-institutional-holders` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to see who institutionally owns a company and who moved last quarter.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/ownership-institutional-holders"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/ownership-institutional-holders', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/ownership-institutional-holders", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/ownership-institutional-holders", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/ownership-institutional-holders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cik` | string |  | SEC Central Index Key. Use when a company has no ticker, or after a rename.  |
| `figi` | string |  | OpenFIGI identifier of the security. Licensed identifier.  |
| `fscl` | string |  | Fiscal.ai's stable company identifier, the `companyFiscalIdentifier` field. The only identifier that survives a ticker change or a relisting, so prefer it when carrying a company between calls.  |
| `isin` | string |  | ISIN of the security. Licensed identifier.  |
| `year` | number |  | Calendar year of the reported quarter. Defaults to the latest reported.  |
| `cusip` | string |  | CUSIP of the security. Licensed identifier.  |
| `ticker` | string |  | Ticker symbol, for example MSFT. Only unique within an exchange, so pass `exchange` with it.  |
| `quarter` | number |  | Quarter, 1 to 4. Pass with `year` to read a historical position rather than the latest.  |
| `exchange` | string |  | Exchange code for `ticker`, for example NASDAQ, or a MIC code for a non-US/CA listing.  |
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `companyKey` | string |  | Exchange and ticker joined by an underscore: `NASDAQ_MSFT` for US and Canadian listings, or MIC code and ticker elsewhere, as in `XWAR_PKN`.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

This endpoint returns institutional ownership records for a specific company by quarter, detailing share counts, total position value, and quarter-over-quarter changes for each institution. Requests require a company identifier—such as companyKey, ticker with exchange, fscl, or cik—with optional year and quarter parameters to view historical positions. Results are paginated and include both the snapshot report date and SEC filing date.

### Use cases

- Identify the largest institutional shareholders of a company and their percentage of shares outstanding.
- Track quarter-over-quarter net changes in institutional holdings to see who accumulated or reduced shares.
- Calculate the reporting lag by comparing the position report date to the SEC filing date.
- Retrieve source filing URLs to audit the underlying 13F document for a specific institution.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/ownership-institutional-holders" \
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
| `year` | number | No | Calendar year of the reported quarter. Defaults to the latest reported. |
| `quarter` | number | No | Quarter, 1 to 4. Pass with `year` to read a historical position rather than the latest. |
| `pageNumber` | number | No | Page number, 1-indexed. |
| `pageSize` | number | No | Rows per page, up to 250. Defaults to 250; page for more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "cik": "2012383",
      "currency": "USD",
      "filingDate": "2026-11-13",
      "funds": [],
      "holderId": "902e37fb-9fb8-4e35-a185-c6a95f25658f",
      "holderName": "BlackRock, Inc.",
      "holderType": "institution",
      "isCalculated": false,
      "isSplitAdjusted": false,
      "members": [],
      "percentOfSharesOutstanding": 7.962129913869551,
      "reportDate": "2026-09-30",
      "shareClassName": "Common Shares",
      "shares": 1157077341,
      "sharesChange": -5919598,
      "sharesChangePercent": -0.5089951487825886,
      "sources": [
        {
          "document": "https://api.fiscal.ai/v1/ownership/filing/0002012383-26-003985/pdf?holderId=902e37fb-9fb8-4e35-a185-c6a95f25658f",
          "filedCurrency": "USD",
          "filedPercent": null,
          "filedShares": 1157077341,
          "filedValue": 385329896040
        }
      ],
      "value": 385329896040,
      "valueChange": 48805101690
    }
  ],
  "pagination": {
    "hasNextPage": true,
    "hasPreviousPage": false,
    "page": 1,
    "pageSize": 250,
    "totalCount": 6258,
    "totalPages": 26
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].holderName` | Name of the reporting institutional shareholder. |
| `data[].shares` | Total number of shares held by the institution at the end of the reporting period. |
| `data[].sharesChange` | Net change in share count compared to the institution's prior quarterly filing. |
| `data[].percentOfSharesOutstanding` | Percentage of the company's total outstanding shares represented by this position. |
| `data[].value` | Reported market value of the holding in the currency specified by currency. |
| `data[].reportDate` | The quarter-end snapshot date for the holdings, formatted as YYYY-MM-DD. |
| `data[].filingDate` | The date the holding was submitted to regulatory authorities, formatted as YYYY-MM-DD. |
| `data[].sources[].document` | URL linking to the parsed filing PDF document for this position. |
| `pagination.totalPages` | Total number of pages available at the current pageSize. |

### Notes

- The reportDate marks the end of the calendar quarter, while filingDate reflects the regulatory submission up to 45 days later.
- Queries default to the latest reported quarter; specify both year and quarter to view a historical period.
- Pagination is 1-indexed via pageNumber, with pageSize supporting up to 250 rows per request.
- To view all companies held by a single institution rather than all holders of a stock, use [fiscal-ai/ownership-holder-holdings](/apis/fiscal-ai/ownership-holder-holdings).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/ownership-institutional-holders.json`](../../../catalog/models/fiscal-ai/ownership-institutional-holders.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/ownership-institutional-holders
