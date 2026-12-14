# US Census Datasets API: pricing, parameters and code examples

`census/datasets` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Search the Census Data API catalog.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "count": 1,
  "next_cursor": null,
  "observed_at_ms": 1789084800000,
  "query": "acs5",
  "records": [
    {
      "dataset": "acs/acs5",
      "description": "The American Community Survey (ACS) is an ongoing survey that provides data every year -- giving communities the current information they need to plan invest...",
      "examples_url": "https://api.census.gov/data/2023/acs/acs5/examples.json",
      "geography_levels": [
        "us"
      ],
      "geography_url": "https://api.census.gov/data/2023/acs/acs5/geography.json",
      "groups_url": "https://api.census.gov/data/2023/acs/acs5/groups.json",
      "identifier": "https://api.census.gov/data/id/ACSDT5Y2023",
      "is_aggregate": true,
      "is_available": true,
      "is_microdata": false,
      "is_timeseries": false,
      "license": "https://creativecommons.org/publicdomain/zero/1.0/",
      "modified": "2024-09-06T17:27:47Z",
      "source_url": "https://api.census.gov/data/2023/acs/acs5",
      "supported_by_data": true,
      "title": "ACS 5-Year Detailed Tables",
      "variables_url": "https://api.census.gov/data/2023/acs/acs5/variables.json",
      "vintage": 2023
    }
  ],
  "retrieved_at": "2026-09-11T00:00:00Z",
  "schema_version": "1.0.0",
  "source_updated_at": null,
  "source_url": "https://api.census.gov/data/2023.json",
  "total": 1,
  "vintage": 2023,
  "warnings": []
}
```

### Notes

- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/datasets.json`](../../../catalog/models/census/datasets.json) · Store page: https://www.sandbase.ai/model/census/datasets
