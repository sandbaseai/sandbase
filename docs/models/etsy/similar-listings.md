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

Listings Etsy recommends as similar to a seed listing: up to `limit` listing cards with title, URL, price, state, shop and primary image. The only discovery surface reachable without a browser session; results are recommendation-driven and vary between calls. No pagination (the API ignores offsets).

### When to use

Fan out from one known listing to related listings. Etsy keyword search is DataDome-gated and not available; use search_suggestions for query completions.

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

### Notes

- Data comes from Etsy through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/similar-listings.json`](../../../catalog/models/etsy/similar-listings.json) · Store page: https://www.sandbase.ai/model/etsy/similar-listings
