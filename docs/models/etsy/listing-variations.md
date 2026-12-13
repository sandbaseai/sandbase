# Etsy Listing Variations API: pricing, parameters and code examples

`etsy/listing-variations` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

A listing shows has_variation_pricing or you need the option values a buyer can pick.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/listing-variations", "listing_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/listing-variations', {'listing_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/listing-variations", {
  "listing_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/listing-variations", sandbase.Params{
	"listing_id": 10,
})
```

Same call via the path form: `POST /v1/api/etsy/listing-variations` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `currency` | string |  | Currency.  |
| `listing_id` | number | yes | Listing id.  |

## Details

This endpoint returns selectable variation options—such as sizes, materials, or finishes—for an Etsy listing, along with their availability and prices in a specified currency. It requires a numeric `listing_id` and accepts an optional `currency` code. It is used when an item indicates variation pricing or when full buyer configuration options are needed.

### Use cases

- Displaying selectable product attributes like size and color on an item detail page.
- Calculating price adjustments across different listing configurations.
- Checking item stock availability for specific option combinations.
- Auditing list prices for each variation tier across a merchant's inventory.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/listing-variations" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Currency. |
| `listing_id` | number | Yes | Listing id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b2ab000b29c629a58310cd93ba0604e950d17d426e15ca65cc47f05f19846dae",
      "capability": "listings/listing_variations",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "ayXWaW49uqE",
      "feedbackToken": "v1.WyJiMmFiMDAwYjI5YzYyOWE1ODMxMGNkOTNiYTA2MDRlOTUwZDE3ZDQyNmUxNWNhNjVjYzQ3ZjA1ZjE5ODQ2ZGFlIiwiZXRzeS1jb20iLCJsaXN0aW5ncy9saXN0aW5nX3ZhcmlhdGlvbnMiLDE3OTcxNT...",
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
      "providerRequestId": "503b1ad1-a441-4aa0-9649-38ee5cdad985",
      "workflowRunId": "503b1ad1-a441-4aa0-9649-38ee5cdad985"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `creditsCost` | The credit cost charged for this request. |
| `alexandria[].alexandriaId` | A unique identifier for the execution record. |
| `alexandria[].capability` | The capability executed for the request, identifying the specific operation. |
| `alexandria[].provider` | The provider name associated with the listing data. |
| `alexandria[].error.code` | A short error string indicating the failure reason, such as `not_found`. |
| `alexandria[].error.message` | A human-readable explanation of why the resource could not be returned. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition. |
| `alexandria[].workflowRunId` | The unique identifier tracking the automated run. |

### Notes

- Obtain the required `listing_id` using [etsy/listing](/apis/etsy/listing) or [etsy/similar-listings](/apis/etsy/similar-listings).
- Prices returned are undiscounted base list prices; active shop discounts must be applied manually from the primary listing details.
- A listing without options will return an empty properties array, and `prices_exact` indicates whether variations have distinct pricing.
- The `currency` parameter can be passed to convert returned variation prices into a specific currency code (e.g., USD).
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/listing-variations.json`](../../../catalog/models/etsy/listing-variations.json) · Store page: https://www.sandbase.ai/model/etsy/listing-variations
