# Upspring Taxonomy Verticals API: pricing, parameters and code examples

`upspring/taxonomy-verticals` · data API · Upspring · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.001 per call · **Modes:** sync

Use first, free, to learn the vertical and category ids the ads and advertiser filters accept.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.001)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "upspring/taxonomy-verticals"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('upspring/taxonomy-verticals', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("upspring/taxonomy-verticals", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "upspring/taxonomy-verticals", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/upspring/taxonomy-verticals` with the body above minus `model`.

## Details

This endpoint returns the full taxonomy of industry verticals and their nested subcategories. It takes no input parameters or request body. The returned identifiers can be used to filter subsequent advertiser and ad queries.

### Use cases

- Populate vertical and category filter menus in an ad analysis user interface.
- Look up category slugs before querying [upspring/advertisers-request](/apis/upspring/advertisers-request).
- Map internal product classifications to the standardized Upspring taxonomy.
- Validate client-submitted vertical identifiers prior to executing ad searches.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/upspring/taxonomy-verticals" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "categories": [
        {
          "id": "womens_clothing",
          "label": "Womens Clothing"
        }
      ],
      "id": "apparel",
      "label": "Apparel"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | List of top-level industry vertical objects containing labels, IDs, and nested categories. |
| `data[].id` | Unique string slug for the vertical, used as a query filter in advertiser and ad endpoints. |
| `data[].label` | Human-readable display name for the industry vertical. |
| `data[].categories[]` | Array of specific subcategories belonging to the parent vertical. |
| `data[].categories[].id` | Unique string slug for the category, used as a query filter in advertiser and ad endpoints. |
| `data[].categories[].label` | Human-readable display name for the subcategory. |

### Notes

- The endpoint requires no request parameters or body.
- The complete taxonomy is returned in a single response without pagination.
- The slug values found in `data[].id` and `data[].categories[].id` should be passed to the filter parameters of [upspring/advertisers-request](/apis/upspring/advertisers-request).
- Data comes from Upspring and is returned as the source publishes it.

### Pricing

$0.001 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/upspring/taxonomy-verticals.json`](../../../catalog/models/upspring/taxonomy-verticals.json) · Store page: https://www.sandbase.ai/model/upspring/taxonomy-verticals
