# JLCPCB Parts List Categories API: pricing, parameters and code examples

`jlcpcb/list-categories` · data API · JLCPCB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Discover category names and ids before a category search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jlcpcb/list-categories"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('jlcpcb/list-categories', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("jlcpcb/list-categories", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "jlcpcb/list-categories", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/jlcpcb/list-categories` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `category_id` | number |  | Top-level category id (source componentSortKeyId) to expand.  |

## Details

Returns the JLCPCB parts library taxonomy, providing category names, IDs, part counts, and subcategory counts. Omitting parameters returns all top-level categories, while providing a category ID returns that category along with its second-level subcategories.

### Use cases

- Retrieve valid category names and IDs to populate search filters in [jlcpcb/search-parts](/apis/jlcpcb/search-parts).
- Display a navigation tree or dropdown menu for electronic component types.
- Monitor component inventory counts across top-level component families.
- Generate direct URLs to JLCPCB parts catalog browse pages.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/jlcpcb/list-categories" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `category_id` | number | No | Top-level category id (source componentSortKeyId) to expand. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "component_count": 1014400,
      "id": 2,
      "name": "Capacitors",
      "subcategory_count": 21,
      "url": "https://jlcpcb.com/parts/1st/Capacitors_2",
      "uuid": "385244332062031874"
    }
  ],
  "count": 58,
  "observed_at_ms": 1797167833615
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The total number of category items returned in the categories array. |
| `observed_at_ms` | The Unix timestamp in milliseconds indicating when the category data was retrieved. |
| `categories[]` | A list of category objects containing metadata and component metrics. |
| `categories[].id` | The numeric identifier for the category, corresponding to the componentSortKeyId. |
| `categories[].name` | The display name of the category or subcategory. |
| `categories[].component_count` | The total number of individual components listed under this category. |
| `categories[].subcategory_count` | The number of child subcategories nested under this category. |
| `categories[].url` | The full web URL to the category page on the JLCPCB website. |
| `categories[].uuid` | The unique string identifier assigned to the category record. |

### Notes

- To expand a specific branch, pass the numeric ID in the `category_id` parameter; omitting it returns only top-level categories.
- The returned category names and IDs can be used to set the category filter parameters in [jlcpcb/search-parts](/apis/jlcpcb/search-parts).
- This endpoint does not use pagination; all matching categories for the request level are returned in a single array.
- Data comes from JLCPCB Parts and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/list-categories.json`](../../../catalog/models/jlcpcb/list-categories.json) · Store page: https://www.sandbase.ai/model/jlcpcb/list-categories
