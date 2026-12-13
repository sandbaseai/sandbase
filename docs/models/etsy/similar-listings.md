# Etsy Similar Listings API: pricing, parameters and code examples

`etsy/similar-listings` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Fan out from one known listing to related listings.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/similar-listings", "listing_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/similar-listings', {'listing_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("etsy/similar-listings", {
  "listing_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "etsy/similar-listings", sandbase.Params{
	"listing_id": 10,
})
```

Same call via the path form: `POST /v1/api/etsy/similar-listings` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Maximum number of listings to return.  |
| `currency` | string |  | Currency.  |
| `listing_id` | number | yes | Seed listing id.  |

## Details

Returns product cards recommended by Etsy as similar to a target seed listing, including titles, shops, and prices. The request requires a numeric `listing_id` and accepts optional `limit` and `currency` parameters. Because results are driven by recommendation models, returned items vary over time.

### Use cases

- Discover alternative or competing products starting from a single known listing.
- Traverse an item category by recursively crawling related product IDs.
- Audit price distributions and seller overlap for recommended items within a niche.
- Display related item carousels to shoppers viewing a specific product.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/similar-listings" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"listing_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `currency` | string | No | Currency. |
| `limit` | number | No | Maximum number of listings to return. |
| `listing_id` | number | Yes | Seed listing id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "d7217c35e38f3f8ad568e29e7bd750ac836b037c636ffe2f8c0754ab33128f4c",
      "capability": "listings/similar_listings",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "aGB4s5_KeWx",
      "feedbackToken": "v1.WyJkNzIxN2MzNWUzOGYzZjhhZDU2OGUyOWU3YmQ3NTBhYzgzNmIwMzdjNjM2ZmZlMmY4YzA3NTRhYjMzMTI4ZjRjIiwiZXRzeS1jb20iLCJsaXN0aW5ncy9zaW1pbGFyX2xpc3RpbmdzIiwxNzk3MTUwNT...",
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
      "providerRequestId": "bfd13518-e576-4c17-a1ba-3e273f0308ea",
      "workflowRunId": "bfd13518-e576-4c17-a1ba-3e273f0308ea"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique identifier for the capability execution instance. |
| `alexandria[].capability` | The API operation invoked, returned as listings/similar_listings. |
| `alexandria[].error.code` | String code classifying the error, such as not_found. |
| `alexandria[].error.message` | Human-readable description of why the request or resource resolution failed. |
| `alexandria[].error.status` | Numeric HTTP-equivalent status code for the error, such as 404. |
| `alexandria[].provider` | Name of the target platform provider, returned as etsy-com. |
| `alexandria[].providerRequestId` | Unique execution request ID assigned to track the upstream query. |
| `alexandria[].workflowRunId` | Identifier for the workflow execution run. |
| `creditsCost` | Total platform request units consumed by this query. |

### Notes

- Pagination is not supported; the endpoint accepts `limit` but ignores offsets.
- Output varies between calls because results depend on Etsy recommendation algorithms rather than static search rankings.
- If a listing does not exist or has no similar items, the endpoint returns an error object with status 404.
- Free-form search is not available; use [etsy/search-suggestions](/apis/etsy/search-suggestions) for query terms or [etsy/listing](/apis/etsy/listing) to inspect details for individual seed IDs.
- Data comes from Etsy and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/similar-listings.json`](../../../catalog/models/etsy/similar-listings.json) · Store page: https://www.sandbase.ai/model/etsy/similar-listings
