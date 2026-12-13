# US Census Datasets API: pricing, parameters and code examples

`census/datasets` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Search the Census Data API catalog.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/datasets"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/datasets', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/datasets", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/datasets", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/census/datasets` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `query` | string |  | Case-insensitive tokens all of which must appear in the dataset path, title or description. Required (>= 2 characters) when vintage is null.  |
| `cursor` | string |  | next_cursor from the previous page.  |
| `vintage` | number |  | Restrict to one vintage year (reads api.census.gov/data/{vintage}.json, ~0.5 s). Null searches the whole catalog (~5 MB, 5-10 s).  |
| `page_size` | number |  | Page size.  |

## Details

Search the Census Data API catalog. Input: free-text query over dataset path, title and description plus an optional vintage (year). Returns one record per dataset/vintage with its API endpoint, metadata links, publication date and supported geography levels.

### When to use

Search the Census Data API catalog. Input: free-text query over dataset path, title and description plus an optional vintage (year). Returns one record per dataset/vintage with its API endpoint, metadata links, publication date and supported geography levels.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/datasets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | next_cursor from the previous page. |
| `page_size` | number | No | Page size. |
| `query` | string | No | Case-insensitive tokens all of which must appear in the dataset path, title or description. Required (>= 2 characters) when vintage is null. |
| `vintage` | number | No | Restrict to one vintage year (reads api.census.gov/data/{vintage}.json, ~0.5 s). Null searches the whole catalog (~5 MB, 5-10 s). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "2cda0ad607ae3b394c0e6b7d13a1686627b8e5c41744b00fdc1d1d203b2203fe",
      "capability": "census/datasets",
      "error": {
        "code": "missing_option",
        "message": "census/datasets requires one of vintage or query.",
        "status": 400
      },
      "feedbackRef": "a10R_3QNF3L",
      "feedbackToken": "v1.WyIyY2RhMGFkNjA3YWUzYjM5NGMwZTZiN2QxM2ExNjg2NjI3YjhlNWM0MTc0NGIwMGZkYzFkMWQyMDNiMjIwM2ZlIiwiY2Vuc3VzLWdvdiIsImNlbnN1cy9kYXRhc2V0cyIsMTc5NzE2Nzc0NF0.R-KkJ7...",
      "provider": "census-gov"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from US Census through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/datasets.json`](../../../catalog/models/census/datasets.json) · Store page: https://www.sandbase.ai/model/census/datasets
