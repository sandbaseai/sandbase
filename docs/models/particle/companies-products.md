# Particle Companies Products API: pricing, parameters and code examples

`particle/companies-products` · data API · Particle · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.05 per call · **Modes:** sync

Use to see what a company sells, structured by segment and product line, for example to match an ad read's offer to a product.

## Pricing

- **$0.05 per call** (USD)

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

This API returns a company's product hierarchy structured as a nested tree of business segments, product lines, and individual products. It requires a company identifier such as an ID, slug, or website domain, and accepts an optional parameter to filter products by lifecycle status.

### Use cases

- Match podcast ad read offers and promo codes to specific catalog products.
- Inspect the business segments and product lines that comprise a company's commercial catalog.
- Filter between active and deprecated products across a company's product history.
- Map competitor product offerings across shared industry segments.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "2ccef9452217382d7a9b506c1f45615a22ec4c7682d47e56d53a2ed032994a71",
      "capability": "companies/products",
      "error": {
        "code": "not_found",
        "message": "Particle has no record with this id. Take ids and slugs from a search response.",
        "status": 404
      },
      "feedbackRef": "aaKjwHl7Uz2",
      "feedbackToken": "v1.WyIyY2NlZjk0NTIyMTczODJkN2E5YjUwNmMxZjQ1NjE1YTIyZWM0Yzc2ODJkNDdlNTZkNTNhMmVkMDMyOTk0YTcxIiwicGFydGljbGUiLCJjb21wYW5pZXMvcHJvZHVjdHMiLDE3OTcxODA5MjZd.RAteM...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "particle",
      "providerRequestId": "5c48dfec-1ec8-4cf1-aca9-a45c9076aafd"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List of provider execution outcomes and query metadata records. |
| `alexandria[].alexandriaId` | Unique 64-character hexadecimal identifier for the request execution. |
| `alexandria[].capability` | The endpoint capability invoked, represented here as 'companies/products'. |
| `alexandria[].error.code` | Machine-readable error category string, such as 'not_found'. |
| `alexandria[].error.message` | Explanation of the error and instructions for resolving it. |
| `alexandria[].error.status` | HTTP status code integer associated with the error condition. |
| `alexandria[].provider` | Identifier of the upstream data source provider. |
| `alexandria[].providerRequestId` | UUID assigned by the underlying provider for tracking the request. |

### Notes

- The `id` parameter accepts a company slug (such as 'nvidia'), a domain (such as 'nvidia.com'), or an internal company ID.
- If an unrecognized identifier is provided, the API returns a 404 error; valid IDs and slugs can be discovered via [particle/companies-search](/apis/particle/companies-search).
- Filter product records by lifecycle stage using a comma-separated string in `status` (defaults to 'active').
- Data comes from Particle and is returned as the source publishes it.

### Pricing

$0.05 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/particle/companies-products.json`](../../../catalog/models/particle/companies-products.json) · Store page: https://www.sandbase.ai/model/particle/companies-products
