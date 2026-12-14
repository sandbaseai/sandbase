# Fiscal.ai Fund Letters Companies API: pricing, parameters and code examples

`fiscal-ai/fund-letters-companies` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to find which companies professional investors are actually writing about, and how heavily, before asking what they said.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-companies"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-companies', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-companies", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-companies", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-companies` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

This endpoint returns a ranked directory of public companies mentioned across investor fund letters, sorted descending by total letter coverage. It accepts optional pagination parameters to cycle through the catalog.

### Use cases

- Rank global companies by overall discussion volume across investment management letters.
- Identify which stocks attract the broadest attention across unique fund managers and individual funds.
- Determine the date range of historical fund letter coverage for a given corporate entity.
- Retrieve persistent company keys and Fiscal identifiers before querying letter transcripts via [fund-letters-company](/apis/fiscal-ai/fund-letters-company).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-companies" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `pageNumber` | number | No | Page number, 1-indexed. |
| `pageSize` | number | No | Rows per page, up to 250. Defaults to 250; page for more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "companyFiscalIdentifier": "FSCLC9GRT8AJP994",
      "companyKey": "NASDAQ_GOOG",
      "displayNameEnglish": "Alphabet Inc.",
      "firstPeriod": "2020Q1",
      "fundCount": 805,
      "headquartersCountryCode": "US",
      "headquartersCountryName": "United States",
      "industry": "Interactive Media & Services",
      "industryGroup": "Media & Entertainment",
      "investorCount": 383,
      "latestPeriod": "2026Q4",
      "letterCount": 2397,
      "marketCapUsd": 3255451200000,
      "primaryListing": {
        "exchangeCode": "NASDAQ",
        "exchangeName": "Nasdaq Stock Market",
        "operatingMic": "XNAS",
        "ticker": "GOOG"
      },
      "sector": "Communication Services",
      "subIndustry": "Interactive Media & Services"
    }
  ],
  "pagination": {
    "hasNextPage": true,
    "hasPreviousPage": false,
    "page": 1,
    "pageSize": 250,
    "totalCount": 9100,
    "totalPages": 37
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].companyFiscalIdentifier` | The unique internal alphanumeric identifier assigned to the company by Fiscal.ai. |
| `data[].companyKey` | Standardized listing identifier composed of the primary exchange and ticker, such as 'NASDAQ_GOOG'. |
| `data[].letterCount` | Total count of fund letters in the database that mention or discuss this company. |
| `data[].investorCount` | Number of unique investor entities or investment firms that have mentioned this company in their letters. |
| `data[].fundCount` | Total count of distinct funds that have referenced the company across all recorded letters. |
| `data[].firstPeriod` | Earliest fiscal period quarter (formatted as YYYYQQ) in which a fund letter reference appears. |
| `data[].latestPeriod` | Most recent fiscal period quarter (formatted as YYYYQQ) associated with fund letter coverage for this company. |
| `data[].marketCapUsd` | Total market capitalization of the company denominated in whole US dollars. |
| `data[].primaryListing.ticker` | Trading symbol for the primary stock listing. |
| `pagination.totalPages` | Total number of pages available given the current pageSize configuration. |

### Notes

- Results are paginated with `pageNumber` (1-indexed) and `pageSize` (default and maximum of 250 rows).
- The returned dataset is pre-sorted from highest to lowest `letterCount`.
- Use `companyKey` with [fund-letters-company](/apis/fiscal-ai/fund-letters-company) to view specific letter extracts, or browse fund authors via [fund-letters-investors](/apis/fiscal-ai/fund-letters-investors).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-companies.json`](../../../catalog/models/fiscal-ai/fund-letters-companies.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-companies
