# JLCPCB Parts List Categories API: pricing, parameters and code examples

`jlcpcb/list-categories` · data API · JLCPCB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Discover category names and ids before a category search.

## Pricing

- **$0.01 per call** (USD)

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

The JLCPCB parts library taxonomy. Without input: every top-level category with its part count and subcategory count. With category_id: that category and its second-level subcategories. Names feed search_parts' category and subcategory filters; URLs point at the category browse pages.

### When to use

Discover category names and ids before a category search.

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

### Notes

- Data comes from JLCPCB Parts through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/jlcpcb/list-categories.json`](../../../catalog/models/jlcpcb/list-categories.json) · Store page: https://www.sandbase.ai/model/jlcpcb/list-categories
