# Etsy Shop Sections API: pricing, parameters and code examples

`etsy/shop-sections` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have a shop_id from a listing and want the shop's catalog structure and active listing counts.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/shop-sections", "shop_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/shop-sections', {'shop_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/shop-sections", {
  "shop_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/shop-sections", sandbase.Params{
	"shop_id": 10,
})
```

Same call via the path form: `POST /v1/api/etsy/shop-sections` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `shop_id` | number | yes | Numeric Etsy shop id (listing.shop.shop_id).  |

## Details

The sections (custom categories) of an Etsy shop with each section's active listing count and display rank. An empty list means the shop has no sections. Listing enumeration per section is DataDome-gated and not available.

### When to use

You have a shop_id from a listing and want the shop's catalog structure and active listing counts.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/shop-sections" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shop_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shop_id` | number | Yes | Numeric Etsy shop id (listing.shop.shop_id). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "7a4f42860e0892ecf5e79d2e05fc576963e8cf43077302a5905c43c04bfef93f",
      "capability": "listings/shop_sections",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "a4LN0fSyi5G",
      "feedbackToken": "v1.WyI3YTRmNDI4NjBlMDg5MmVjZjVlNzlkMmUwNWZjNTc2OTYzZThjZjQzMDc3MzAyYTU5MDVjNDNjMDRiZmVmOTNmIiwiZXRzeS1jb20iLCJsaXN0aW5ncy9zaG9wX3NlY3Rpb25zIiwxNzk3MTUwNTQ2XQ...",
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
      "provider": "etsy-com",
      "providerRequestId": "d1449778-342a-4af6-975f-09ae4bff961c",
      "workflowRunId": "d1449778-342a-4af6-975f-09ae4bff961c"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Etsy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/shop-sections.json`](../../../catalog/models/etsy/shop-sections.json) · Store page: https://www.sandbase.ai/model/etsy/shop-sections
