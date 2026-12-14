# Fiscal.ai Fund Letters Investors API: pricing, parameters and code examples

`fiscal-ai/fund-letters-investors` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.03 per call · **Modes:** sync

Call to find the investorId for a firm, or to pick firms by style or sector focus before reading any letters.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.03)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-investors"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-investors', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-investors", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-investors", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/fiscal-ai/fund-letters-investors` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `pageSize` | number |  | Rows per page, up to 250. Defaults to 250; page for more.  |
| `pageNumber` | number |  | Page number, 1-indexed.  |

## Details

Returns a paginated list of investment firms covered in fund letters, sorted descending by total coverage. It accepts optional pagination parameters specifying the page number and page size.

### Use cases

- Look up unique investor IDs to pass into detailed fund letter queries.
- Filter institutional managers by investment style, asset class, or sector focus.
- Identify the most active or heavily covered fund managers based on total thesis count and letter volume.
- Discover manager principals and team leads associated with specific investment firms.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-investors" \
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
      "companyCount": 1011,
      "firstPeriod": "2021Q3",
      "fundCount": 171,
      "geographicFocus": [
        "global"
      ],
      "investorId": "fscl_investor_5JDV8VCF722",
      "investorName": "Liontrust Asset Management",
      "investorType": "asset_manager",
      "investorTypeDisplayName": "Asset Manager",
      "latestPeriod": "2026Q4",
      "letterCount": 1619,
      "principalNames": [
        "Global Fixed Income Team"
      ],
      "sectorFocus": [
        "generalist"
      ],
      "styleTags": [
        "active_management"
      ],
      "thesisCount": 8117
    }
  ],
  "pagination": {
    "hasNextPage": true,
    "hasPreviousPage": false,
    "page": 1,
    "pageSize": 250,
    "totalCount": 1208,
    "totalPages": 5
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[].investorId` | Unique string identifier for the investment firm, prefixed with fscl_investor_. |
| `data[].investorName` | The legal or operating name of the investment firm or publisher. |
| `data[].investorType` | Internal classification key for the firm type, such as asset_manager or research_publisher. |
| `data[].letterCount` | Total count of published letters cataloged for this firm. |
| `data[].thesisCount` | Total number of individual investment theses extracted across all letters from this firm. |
| `data[].companyCount` | Total number of unique companies discussed across the firm's letters. |
| `data[].firstPeriod` | The earliest calendar quarter covered by the firm's letters, formatted as YYYYQQ (e.g., 2021Q3). |
| `data[].styleTags[]` | List of qualitative investment approach tags, such as value, contrarian, or quality_growth. |
| `data[].principalNames[]` | Names of portfolio managers, lead analysts, or key principals tied to the firm. |
| `pagination.totalCount` | Total number of investor firms matching the query across all pages. |

### Notes

- Pagination is 1-indexed via `pageNumber`, with `pageSize` allowing up to 250 records per request and defaulting to 250.
- Results are pre-sorted by overall coverage volume, placing the most prolific firms first.
- Use the returned `investorId` values to fetch specific firm profiles and holdings via [fiscal-ai/fund-letters-investor](/apis/fiscal-ai/fund-letters-investor) or query their published letters via [fiscal-ai/fund-letters-list](/apis/fiscal-ai/fund-letters-list).
- Data comes from Fiscal.ai and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-investors.json`](../../../catalog/models/fiscal-ai/fund-letters-investors.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-investors
