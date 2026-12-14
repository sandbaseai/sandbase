# Particle Companies Products API: pricing, parameters and code examples

`particle/companies-products` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.05 per call · **Modes:** sync

Use to see what a company sells, structured by segment and product line, for example to match an ad read's offer to a product.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.05)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "particle/companies-products", "id": "nvidia"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-products', {'id': 'nvidia'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/companies-products", {
  "id": "nvidia"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/companies-products", sandbase.Params{
	"id": "nvidia",
})
```

Same call via the path form: `POST /v1/api/particle/companies-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `status` | string |  | Lifecycle statuses to include, comma-separated. Default active.  |

## Details

The Particle Companies Products API returns a company's product catalog organized as a nested hierarchical tree spanning business segments, product lines, and individual products. Requests require a company identifier—supplied as a slug, domain, or ID—and accept optional filters for lifecycle status.

### Use cases

- Map specific advertised offerings from sponsor ad reads to a parent product line or business segment.
- Catalog a competitor's active hardware, software, and service lines for market research.
- Enrich company profile directories with structured, multi-tier product hierarchies.
- Filter out discontinued offerings to evaluate only currently active product catalogs.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "nvidia"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `status` | string | No | Lifecycle statuses to include, comma-separated. Default active. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "children": [
        {
          "children": [
            {
              "company_id": "nvidia.com",
              "description": "Open portfolio of reasoning vision-language-action models for autonomous vehicles",
              "id": "4Bx7UWme0NQxSQEjsYDOou",
              "level": "product",
              "name": "Alpamayo Reasoning Models",
              "status": "active",
              "updated_at": "2026-03-25T09:54:23.664643Z"
            }
          ],
          "company_id": "nvidia.com",
          "description": "Complete end-to-end platform for autonomous vehicle development from cloud to vehicle including hardware and software",
          "id": "7VQYG7n4qmjnyPjRI9BmGq",
          "level": "product_line",
          "name": "NVIDIA DRIVE",
          "product_url": "https://www.nvidia.com/en-us/self-driving-cars/",
          "status": "active",
          "updated_at": "2026-03-25T09:54:18.106563Z"
        }
      ],
      "company_id": "nvidia.com",
      "description": "AI platforms and solutions for autonomous and electric vehicles",
      "id": "6BsVni5re7N3JP5H5BzVjD",
      "level": "segment",
      "name": "Automotive",
      "product_url": "https://www.nvidia.com/en-us/solutions/autonomous-vehicles/",
      "status": "active",
      "updated_at": "2026-03-25T09:53:13.651964Z"
    }
  ],
  "has_more": false
}
```

### Response fields

| Field | Meaning |
|---|---|
| `data[]` | Top-level array of the company's highest-level business units or segments. |
| `data[].id` | Unique alphanumeric identifier for the segment, product line, or product node. |
| `data[].company_id` | The root domain identifier of the company owning the product node, such as nvidia.com. |
| `data[].name` | The display name of the segment, product line, or product. |
| `data[].description` | A summary detailing what the segment, product line, or individual product does. |
| `data[].level` | The tier of the node within the product hierarchy, indicating segment, product_line, or product. |
| `data[].status` | The operational lifecycle status of the item, such as active. |
| `data[].product_url` | The direct web address linking to the product, product line, or segment page. |
| `data[].updated_at` | ISO 8601 UTC timestamp indicating when the catalog node was last updated. |
| `data[].children[]` | Nested array of lower-tier nodes, containing product lines under segments or products under product lines. |

### Notes

- The required `id` parameter accepts a company slug (such as `nvidia`), a domain name (`nvidia.com`), or an internal company ID.
- The optional `status` parameter accepts a comma-separated list of lifecycle statuses, defaulting to `active`.
- Hierarchy depth is standard across responses, nesting from `segment` to `product_line` down to `product` level objects.
- If you need to locate valid company slugs or domains first, query [particle/companies-search](/apis/particle/companies-search).
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-products.json`](../../../catalog/models/particle/companies-products.json) · Store page: https://www.sandbase.ai/model/particle/companies-products
