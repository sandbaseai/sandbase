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

The US Census Datasets API searches the Census Data API catalog and returns matching datasets by path, title, and description. Each record provides dataset endpoints, metadata URLs, publication dates, and supported geography levels. Requests require at least one parameter: a text search query or a specific vintage year.

### Use cases

- Find available Census API datasets and endpoints for a specific survey topic like housing or poverty.
- List all Census datasets published for a specific vintage year.
- Locate the base API endpoint and documentation links for a target dataset.
- Identify supported geographic breakdown levels available within a specific dataset before querying data.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of dataset catalog search results or status records. |
| `alexandria[].alexandriaId` | A unique identifier string for the catalog operation or record. |
| `alexandria[].capability` | The specific capability name executed, such as census/datasets. |
| `alexandria[].provider` | The data source provider identifier, here census-gov. |
| `alexandria[].error` | Error details returned when a required query parameter is missing or invalid. |
| `alexandria[].error.code` | Machine-readable error classification string, such as missing_option. |
| `alexandria[].error.message` | Human-readable explanation of why the catalog request failed. |
| `alexandria[].error.status` | The numeric HTTP status code associated with the error. |

### Notes

- You must provide either a 'vintage' year or a 'query' string of at least 2 characters; sending an empty object triggers a 400 error.
- Supplying 'vintage' restricts the search to that year and responds significantly faster (~0.5 s) than searching the entire multi-megabyte catalog (~5-10 s).
- Results support cursor-based pagination using 'cursor' and 'page_size'.
- To inspect available dimensions or spatial breakdowns for a found dataset, use [census/variables](/apis/census/variables) or [census/geographies](/apis/census/geographies).
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/datasets.json`](../../../catalog/models/census/datasets.json) · Store page: https://www.sandbase.ai/model/census/datasets
