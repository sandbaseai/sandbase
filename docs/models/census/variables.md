# US Census Variables API: pricing, parameters and code examples

`census/variables` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List variables of one dataset vintage.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/variables", "dataset": "acs/acs5", "vintage": 2023}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/variables', {'dataset': 'acs/acs5', 'vintage': 2023})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/variables", {
  "dataset": "acs/acs5",
  "vintage": 2023
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/variables", sandbase.Params{
	"dataset": "acs/acs5",
	"vintage": 2023,
})
```

Same call via the path form: `POST /v1/api/census/variables` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `group` | string |  | Table id, e.g. B01003, S0101, DP05, P1. Pattern: ^[A-Za-z0-9_]{1,40}$.  |
| `query` | string |  | Tokens matched against group name/description (when no group is given; the first 5 matching groups are listed) or variable name/label/concept (within a group). Datasets with at most 5 tables (cbp, pep/population) whose…  |
| `cursor` | string |  | Cursor.  |
| `dataset` | string | yes | Data API dataset path, e.g. acs/acs5, acs/acs5/profile, dec/pl, cbp. Pattern: ^[A-Za-z0-9_/]+$.  |
| `vintage` | number | yes | Vintage.  |
| `page_size` | number |  | Page size.  |

## Details

This API returns variable metadata for a specified US Census dataset and vintage. It requires the dataset path and vintage year, along with an optional table group ID or text query to locate variables. Each record includes the variable ID, descriptive label, concept, predicate data type, and associated group.

### Use cases

- Look up variable IDs like estimates and margins of error for a known Census table such as B01003.
- Search for demographic or economic variables by keywords across variable labels and concepts.
- Determine the data type of specific Census variables before building automated ingestion pipelines.
- Inspect metadata and field annotations when migrating between different vintage years of a survey dataset.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/variables" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dataset": "acs/acs5", "group": "B01003", "vintage": 2023}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `cursor` | string | No | Cursor. |
| `dataset` | string | Yes | Data API dataset path, e.g. acs/acs5, acs/acs5/profile, dec/pl, cbp. Pattern: ^[A-Za-z0-9_/]+$. |
| `group` | string | No | Table id, e.g. B01003, S0101, DP05, P1. Pattern: ^[A-Za-z0-9_]{1,40}$. |
| `page_size` | number | No | Page size. |
| `query` | string | No | Tokens matched against group name/description (when no group is given; the first 5 matching groups are listed) or variable name/label/concept (within a group). Datasets with at most 5 tables (cbp, pep/population) whose descriptions do not match are searched by variable label instead. |
| `vintage` | number | Yes | Vintage. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "count": 6,
  "dataset": "acs/acs5",
  "group": "B01003",
  "next_cursor": null,
  "observed_at_ms": 1797262559231,
  "records": [
    {
      "attributes": [],
      "concept": "Total Population",
      "dataset": "acs/acs5",
      "group": "B01003",
      "label": "Estimate!!Total",
      "limit": 0,
      "name": "B01003_001E",
      "predicate_only": true,
      "predicate_type": "int",
      "scale": null,
      "source_url": "https://api.census.gov/data/2023/acs/acs5/groups/B01003.json",
      "unit": null,
      "vintage": 2023
    }
  ],
  "retrieved_at": "2026-12-14T15:35:59Z",
  "schema_version": "1.0.0",
  "source_updated_at": null,
  "source_url": "https://api.census.gov/data/2023/acs/acs5/groups/B01003.json",
  "total": 6,
  "vintage": 2023,
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `complete` | Indicates whether the entire result set was returned without truncation. |
| `count` | The number of variable records included in the current response page. |
| `total` | The total number of variables matching the query across all pages. |
| `next_cursor` | Opaque pagination cursor string to fetch the subsequent page of results, or null if on the last page. |
| `records[].name` | The Census variable identifier used in data queries, such as B01003_001E. |
| `records[].label` | The hierarchical label describing the variable, separated by double exclamation marks. |
| `records[].concept` | The overarching topic or table description associated with the variable. |
| `records[].predicate_type` | The data type of the variable value, such as int or string. |
| `records[].group` | The table identifier that the variable belongs to, such as B01003. |
| `records[].source_url` | The Census Bureau endpoint URL from which this variable metadata was retrieved. |

### Notes

- Pagination is controlled using `page_size` and the opaque `cursor` parameter; `next_cursor` will be null when all records have been read.
- When `group` is omitted, `query` searches against table group titles and descriptions, returning the first 5 matching groups.
- Discover valid dataset paths and available survey years using the [census/datasets](/apis/census/datasets) API before looking up variables.
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/variables.json`](../../../catalog/models/census/variables.json) · Store page: https://www.sandbase.ai/model/census/variables
