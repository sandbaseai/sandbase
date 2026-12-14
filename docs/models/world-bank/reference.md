# World Bank Reference API: pricing, parameters and code examples

`world-bank/reference` · data API · World Bank · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find valid `topic_id`, `region`, `income_level` or `lending_type` codes.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "world-bank/reference", "kind": "topic"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('world-bank/reference', {'kind': 'topic'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("world-bank/reference", {
  "kind": "topic"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "world-bank/reference", sandbase.Params{
	"kind": "topic",
})
```

Same call via the path form: `POST /v1/api/world-bank/reference` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `code` | string |  | One item: topic id (3), region code (SSF), income level (LIC) or lending type (IDX). Pattern: ^[A-Za-z0-9]{1,4}$.  |
| `kind` | string | yes | Kind.  |

## Details

This API returns standardized World Bank reference lists, including topics, geographical regions, income levels, and lending types. Requests require a category kind and can optionally include a specific code to look up a single entry. The returned classification codes are used as inputs for filtering data across other World Bank endpoints.

### Use cases

- Retrieve valid region codes and income level codes before filtering country queries.
- Fetch all standard development topic IDs to organize indicator categories.
- Look up the name and scope description for a specific reference code.
- List all World Bank lending types to classify country financing eligibility.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/world-bank/reference" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"kind": "topic"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `code` | string | No | One item: topic id (3), region code (SSF), income level (LIC) or lending type (IDX). Pattern: ^[A-Za-z0-9]{1,4}$. |
| `kind` | string | Yes | Kind. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "kind": "topic",
  "next_page": null,
  "observed_at_ms": 1797196890855,
  "page": 1,
  "pages": 1,
  "per_page": 500,
  "records": [
    {
      "description": "For the 70 percent of the world's poor who live in rural areas, agriculture is the main source of income and employment. But depletion and degradation of lan...",
      "id": "1",
      "iso2_code": null,
      "kind": "topic",
      "name": "Agriculture & Rural Development"
    }
  ],
  "source_url": "https://api.worldbank.org/v2/topic?format=json&per_page=500",
  "total": 21,
  "warnings": []
}
```

### Response fields

| Field | Meaning |
|---|---|
| `kind` | The reference category requested, such as topic, region, income_level, or lending_type. |
| `page` | The current page number of the returned record list. |
| `total` | The total number of reference records available for the requested kind. |
| `records[].id` | The unique identifier or classification code for the reference item. |
| `records[].name` | The official display name of the reference item. |
| `records[].description` | A text summary describing the scope or definition of the reference item. |
| `records[].iso2_code` | The two-character ISO code associated with the item, or null if not applicable. |
| `observed_at_ms` | Unix epoch timestamp in milliseconds when the response data was retrieved. |

### Notes

- Pass a `code` parameter matching the regex `^[A-Za-z0-9]{1,4}$` to look up a single item instead of retrieving the full list.
- Field values like `iso2_code` are null for categories such as topics that do not map to ISO country standards.
- Use the returned reference IDs as filter parameters in [world-bank/countries](/apis/world-bank/countries) and [world-bank/indicators](/apis/world-bank/indicators).
- Data comes from World Bank and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/world-bank/reference.json`](../../../catalog/models/world-bank/reference.json) · Store page: https://www.sandbase.ai/model/world-bank/reference
