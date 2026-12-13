# Fiscal.ai Fund Letters List API: pricing, parameters and code examples

`fiscal-ai/fund-letters-list` · data API · Fiscal.ai · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.03 per call · **Modes:** sync

Call to see what was published in a quarter.

## Pricing

- **$0.03 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fiscal-ai/fund-letters-list", "year": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('fiscal-ai/fund-letters-list', {'year': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("fiscal-ai/fund-letters-list", {
  "year": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "fiscal-ai/fund-letters-list", sandbase.Params{
	"year": 10,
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

One letter per row. Paginated: the body also carries a `pagination` block with page, pageSize, totalCount, totalPages, hasNextPage and hasPreviousPage.

### When to use

Call to see what was published in a quarter. Returns the letter index rather than the letters - take a letterId to fund-letters/detail for the content.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/fiscal-ai/fund-letters-list" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"year": 10}'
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
  "alexandria": [
    {
      "alexandriaId": "6f3f95813f305078a381ca4abe42eccde820cbc8c9ef6c24992e9d191d790dad",
      "capability": "fund-letters/list",
      "error": {
        "code": "invalid_option",
        "message": "Fiscal.ai rejected these options. Check the company identifiers and the event key.",
        "status": 400
      },
      "feedbackRef": "aqzj_nNfJDK",
      "feedbackToken": "v1.WyI2ZjNmOTU4MTNmMzA1MDc4YTM4MWNhNGFiZTQyZWNjZGU4MjBjYmM4YzllZjZjMjQ5OTJlOWQxOTFkNzkwZGFkIiwiZmlzY2FsLWFpIiwiZnVuZC1sZXR0ZXJzL2xpc3QiLDE3OTcxNTA1NzZd.ubF2g...",
      "provider": "fiscal-ai",
      "providerRequestId": "10c80661-f6fc-428d-8951-3fcdba99de43"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Fiscal.ai through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.03 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/fiscal-ai/fund-letters-list.json`](../../../catalog/models/fiscal-ai/fund-letters-list.json) · Store page: https://www.sandbase.ai/model/fiscal-ai/fund-letters-list
