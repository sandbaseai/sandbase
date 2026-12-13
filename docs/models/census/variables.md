# US Census Variables API: pricing, parameters and code examples

`census/variables` · data API · US Census Bureau · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List variables of one dataset vintage.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "census/variables", "dataset": "acs/acs5", "vintage": 2000}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('census/variables', {'dataset': 'acs/acs5', 'vintage': 2000})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("census/variables", {
  "dataset": "acs/acs5",
  "vintage": 2000
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "census/variables", sandbase.Params{
	"dataset": "acs/acs5",
	"vintage": 2000,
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

This API returns variable metadata for a specified US Census dataset and vintage, including variable names, concepts, groups, and labels. Requests require a dataset path and vintage year, along with either a group table identifier or a search query. It enables programmatic discovery of variable codes needed to construct data queries.

### Use cases

- Look up all variable identifiers and labels within an American Community Survey table such as DP05 or B01003.
- Search for variables across a dataset vintage by keyword to locate metrics covering specific demographic or economic attributes.
- Identify predicate types and units of measurement for census metrics before querying tabular data endpoints.
- Explore variable changes across different vintage years for a given survey program.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/census/variables" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"dataset": "acs/acs5", "vintage": 2000}'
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
  "alexandria": [
    {
      "alexandriaId": "605c09d2ba8c2afce03e4ac3c78da8f8574f3eff90dd31bd27fe657599521e4c",
      "capability": "census/variables",
      "error": {
        "code": "missing_option",
        "message": "census/variables requires one of query or group.",
        "status": 400
      },
      "feedbackRef": "aqW9TIpXOFQ",
      "feedbackToken": "v1.WyI2MDVjMDlkMmJhOGMyYWZjZTAzZTRhYzNjNzhkYThmODU3NGYzZWZmOTBkZDMxYmQyN2ZlNjU3NTk5NTIxZTRjIiwiY2Vuc3VzLWdvdiIsImNlbnN1cy92YXJpYWJsZXMiLDE3OTcxNjc3NThd.dd8Cd...",
      "provider": "census-gov"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | An array containing execution results or error details for the census variable request. |
| `alexandria[].alexandriaId` | A unique hex-encoded identifier for the variable query execution. |
| `alexandria[].capability` | The specific capability name invoked, here 'census/variables'. |
| `alexandria[].error.code` | The machine-readable error classification string returned when a request fails validation. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed, such as a missing query or group parameter. |
| `alexandria[].error.status` | The HTTP status code associated with the error, such as 400 for bad requests. |
| `alexandria[].feedbackRef` | A short reference string used for logging and tracking the API request. |
| `alexandria[].feedbackToken` | A signed security and feedback token associated with the execution result. |
| `alexandria[].provider` | The data provider identifier corresponding to the upstream source, such as 'census-gov'. |

### Notes

- Requests require a valid `dataset` path (such as `acs/acs5`) and a `vintage` year, plus at least one of `group` or `query`.
- Pagination is controlled using the `page_size` parameter (numeric) and the `cursor` string.
- You can find valid dataset paths and available years using the [census/datasets](/apis/census/datasets) endpoint.
- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/variables.json`](../../../catalog/models/census/variables.json) · Store page: https://www.sandbase.ai/model/census/variables
