# Fiscal.ai Fund Letters List API: pricing, parameters and code examples

`fiscal-ai/fund-letters-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to see what was published in a quarter.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-list", "year": 2024}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-list', {'year': 2024})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-list", {
  "year": 2024
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-list", sandbase.Params{
	"year": 2024,
})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-list` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `year` | number | yes | Calendar year of the reporting period, 2020 or later. Upstream refuses the call without it.  |
| `fundId` | string |  | Restrict to one fund, by id.  |
| `quarter` | number |  | Quarter, 1 to 4. Omit for the whole year.  |
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `investorId` | string |  | Restrict to one investment firm, by id from fund-letters/investors.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

This endpoint returns a paginated index of shareholder and fund letters published by investment managers for a given reporting period. It requires a calendar year (2020 or later) and accepts optional filters for quarter, investor ID, and fund ID. To read the full text or thesis details of a letter, use the returned letter ID with the detail endpoint.

### Use cases

- List all fund commentary letters released across the market for a specific calendar quarter.
- Monitor new letters published by a specific investment firm using an investor ID.
- Track fund commentary mentioning specific tickers by scanning tagged company metadata.
- Build a document catalog of hedge fund and wealth manager quarterly reports for archival.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"year": 2024}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `year` | number | Yes | Calendar year of the reporting period, 2020 or later. Upstream refuses the call without it. |
| `quarter` | number | No | Quarter, 1 to 4. Omit for the whole year. |
| `investorId` | string | No | Restrict to one investment firm, by id from fund-letters/investors. |
| `fundId` | string | No | Restrict to one fund, by id. |
| `pageNumber` | number | No | Page number, 1-indexed. |
| `pageSize` | number | No | Rows per page, up to 250. Defaults to 250; page for more. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "companyKeys": [
        "XLON_IWG"
      ],
      "companyTickers": [
        "IWG"
      ],
      "firstPublishedAt": "2026-07-02T18:12:19Z",
      "fundId": "fscl_fund_3DGY3UTW257",
      "fundName": "1 Main Capital Partners, L.P.",
      "fundType": "investment_partnership",
      "investorId": "fscl_investor_5AQG4VQD414",
      "investorName": "1 Main Capital",
      "keyTopics": [
        "market_breadth"
      ],
      "letterId": "fscl_document_3SGP7XRN743",
      "letterType": "quarterly_letter",
      "pdfSha256": "12dd90a0625ca499a0cf816da75e452ab1d99fab77113bb40d14e5deeda3c1eb",
      "periodLabel": "Q4 2024",
      "publicationDate": "2025-02-01",
      "reportPeriod": "2024Q4",
      "reportPeriodQuarter": 4,
      "reportPeriodType": "quarterly",
      "reportPeriodYear": 2024,
      "thesisCount": 1,
      "title": "1 Main Capital Partners Q4 2024 Letter",
      "updatedAt": "2026-09-07T15:14:19Z"
    }
  ],
  "pagination": {
    "hasNextPage": true,
    "hasPreviousPage": false,
    "page": 1,
    "pageSize": 250,
    "totalCount": 7649,
    "totalPages": 31
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].letterId` | Unique document identifier used to fetch full content from the detail endpoint. |
| `data[].investorId` | Identifier for the investment firm that issued the letter. |
| `data[].fundId` | Identifier for the specific fund or vehicle the letter covers. |
| `data[].companyTickers[]` | Stock ticker symbols mentioned or analyzed within the letter. |
| `data[].keyTopics[]` | Standardized thematic tags assigned to the letter, such as macroeconomic trends or inflation. |
| `data[].thesisCount` | Number of distinct investment theses identified in the letter. |
| `data[].publicationDate` | Calendar date when the letter was published in YYYY-MM-DD format, or null if unknown. |
| `pagination.page` | Current page number in the paginated result set, starting at 1. |
| `pagination.totalCount` | Total count of fund letters matching the query parameters. |

### Notes

- The `year` parameter is required and must be 2020 or later; omitting it will cause the request to fail.
- The `quarter` parameter accepts integers 1 through 4; omit it to retrieve all letters for the calendar year.
- Results return up to 250 records per page by default; inspect `pagination.hasNextPage` to determine if additional pages are available.
- To access the parsed body and investment thesis breakdowns for a specific document, pass `letterId` to [fiscal-ai/fund-letters-detail](/apis/fiscal-ai/fund-letters-detail).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-list.json`](../../../catalog/models/fiscal-ai/fund-letters-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-list
