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
  -d '{"model": "particle/companies-products", "id": "<id>"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('particle/companies-products', {'id': '<id>'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("particle/companies-products", {
  "id": "<id>"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "particle/companies-products", sandbase.Params{
	"id": "<id>",
})
```

Same call via the path form: `POST /v1/api/particle/companies-products` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `id` | string | yes | Company slug (for example nvidia), domain (nvidia.com), or id.  |
| `status` | string |  | Lifecycle statuses to include, comma-separated. Default active.  |

## Details

The company's product hierarchy as a nested tree: segments containing product lines containing products.

### When to use

Use to see what a company sells, structured by segment and product line, for example to match an ad read's offer to a product.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/particle/companies-products" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"id": "<id>"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `id` | string | Yes | Company slug (for example nvidia), domain (nvidia.com), or id. |
| `status` | string | No | Lifecycle statuses to include, comma-separated. Default active. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": [
    {
      "id": "<id>",
      "company_id": "<company_id>",
      "name": "<name>",
      "level": "<level>",
      "description": "<description>",
      "status": "<status>",
      "product_url": "<product_url>",
      "children": [],
      "updated_at": "<updated_at>"
    }
  ]
}
```

### Notes

- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-products.json`](../../../catalog/models/particle/companies-products.json) · Store page: https://www.sandbase.ai/model/particle/companies-products
