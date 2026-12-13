# Fiscal.ai Fund Letters Investors API: pricing, parameters and code examples

`fiscal-ai/fund-letters-investors` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call to find the investorId for a firm, or to pick firms by style or sector focus before reading any letters.

## Pricing

- **$0.03 per call** (USD)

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

One firm per row, most covered first. Paginated: the body also carries a `pagination` block with page, pageSize, totalCount, totalPages, hasNextPage and hasPreviousPage.

### When to use

Call to find the investorId for a firm, or to pick firms by style or sector focus before reading any letters. Sorted by coverage, so the most-covered firms come first.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "investorId": "<investorId>",
      "investorName": "<investorName>",
      "investorType": "<investorType>",
      "fundCount": 0,
      "letterCount": 0,
      "companyCount": 0,
      "thesisCount": 0,
      "firstPeriod": "<firstPeriod>",
      "latestPeriod": "<latestPeriod>",
      "styleTags": [],
      "sectorFocus": [],
      "geographicFocus": [],
      "principalNames": []
    }
  ]
}
```

### Notes

- Data comes from Fiscal.ai through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-investors.json`](../../../catalog/models/fiscal-ai/fund-letters-investors.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-investors
