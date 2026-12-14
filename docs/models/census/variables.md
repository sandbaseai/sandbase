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

List variables of one dataset vintage. Input: dataset path and vintage, plus a group (table id such as B01003 or DP05) and/or a free-text query matched against group descriptions and variable labels. Returns variable name, verbatim label, concept, predicate type, group and the unit phrase the label carries.

### When to use

List variables of one dataset vintage. Input: dataset path and vintage, plus a group (table id such as B01003 or DP05) and/or a free-text query matched against group descriptions and variable labels. Returns variable name, verbatim label, concept, predicate type, group and the unit phrase the label carries.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "complete": true,
  "count": 1,
  "dataset": "acs/acs5",
  "group": "B01003",
  "next_cursor": null,
  "observed_at_ms": 1789084800000,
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
  "retrieved_at": "2026-09-11T00:00:00Z",
  "schema_version": "1.0.0",
  "source_updated_at": null,
  "source_url": "https://api.census.gov/data/2023/acs/acs5/groups/B01003.json",
  "total": 6,
  "vintage": 2023,
  "warnings": []
}
```

### Notes

- Data comes from US Census and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/census/variables.json`](../../../catalog/models/census/variables.json) · Store page: https://www.sandbase.ai/model/census/variables
