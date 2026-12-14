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

The US Census Datasets API searches the Census Data API catalog to return metadata records for available surveys and datasets. It accepts a free-text search string and an optional vintage year to narrow results. Each result provides direct API endpoints, documentation URLs, publication dates, and supported geographic levels.

### Use cases

- Discover the exact Census API endpoint paths and metadata URLs for specific surveys like the American Community Survey.
- Verify which geographic summary levels, such as county or state, are supported by a particular survey vintage.
- Inspect links to variable definitions and group definitions prior to querying dataset tables.
- Audit available survey releases and update timestamps for a specific reference year.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/datasets" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "acs5", "vintage": 2023}'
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
  "complete": true,
  "count": 4,
  "next_cursor": null,
  "observed_at_ms": 1797262553692,
  "query": "acs5",
  "records": [
    {
      "dataset": "acs/acs5/cprofile",
      "description": "The American Community Survey (ACS) is an ongoing survey that provides data every year -- giving communities the current information they need to plan invest...",
      "examples_url": "https://api.census.gov/data/2023/acs/acs5/cprofile/examples.json",
      "geography_levels": [
        "us"
      ],
      "geography_url": "https://api.census.gov/data/2023/acs/acs5/cprofile/geography.json",
      "groups_url": "https://api.census.gov/data/2023/acs/acs5/cprofile/groups.json",
      "identifier": "https://api.census.gov/data/id/ACSCP5Y2023",
      "is_aggregate": true,
      "is_available": true,
      "is_microdata": false,
      "is_timeseries": false,
      "license": "https://creativecommons.org/publicdomain/zero/1.0/",
      "modified": "2024-09-06T17:27:40Z",
      "source_url": "https://api.census.gov/data/2023/acs/acs5/cprofile",
      "supported_by_data": true,
      "title": "ACS 5-Year Comparison Profiles",
      "variables_url": "https://api.census.gov/data/2023/acs/acs5/cprofile/variables.json",
      "vintage": 2023
    }
  ],
  "retrieved_at": "2026-12-14T15:35:53Z",
  "schema_version": "1.0.0",
  "source_updated_at": "2024-09-06T17:27:50Z",
  "source_url": "https://api.census.gov/data/2023.json",
  "total": 4,
  "vintage": 2023,
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of dataset records returned in the current response page. |
| `total` | The total number of dataset records matching the search query across all pages. |
| `records[].dataset` | The relative path identifier for the dataset within the Census API. |
| `records[].title` | The human-readable title of the dataset or survey. |
| `records[].vintage` | The four-digit reference year for the dataset. |
| `records[].source_url` | The base URL used to query data from this specific dataset and vintage. |
| `records[].variables_url` | The JSON endpoint URL listing all variables available within this dataset. |
| `records[].geography_levels[]` | A geographic hierarchy identifier supported by the dataset, such as 'us', 'state', or 'county'. |
| `records[].modified` | An ISO 8601 UTC timestamp indicating when the dataset was last updated by the source. |

### Notes

- When vintage is not provided, query is required and must contain at least 2 characters.
- Omitting vintage queries the entire catalog and takes significantly longer (5–10 seconds) than scoping to a specific year (~0.5 seconds).
- Pagination is handled via cursor and page_size parameters, returning next_cursor when further pages exist.
- To retrieve the exact field names or geography hierarchies found in these records, inspect the endpoints using [census/variables](/apis/census/variables) or [census/geographies](/apis/census/geographies).
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/datasets.json`](../../../catalog/models/census/datasets.json) · Store page: https://www.sandbase.ai/model/census/datasets
