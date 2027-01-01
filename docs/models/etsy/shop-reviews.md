# Etsy Shop Reviews API (etsy/shop-reviews): pricing, parameters and code examples

`etsy/shop-reviews` · data API · Etsy · callable with one SandBase API key from curl, Python, TypeScript and Go.

[Platform directory](../../../docs/platforms/etsy.md) · [Browse by type](../../../docs/INDEX.md#api) · [Check current pricing with the CLI](https://sandbaseai.github.io/cli/?model=etsy%2Fshop-reviews#inspect)

**Price:** variable (reference: $0.00203) · **Modes:** sync

List customer reviews for an Etsy shop by shop name, sorted newest first. Each record includes the star rating, review text, reviewer name, timestamp, and associated product listing details.

## Pricing

- Usage-based. Billed per call from metered usage; the reference price is typical. Reference: **$0.00203**

## Call it

[Set your API key](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Fshop-reviews#format) and [check authentication](https://sandbaseai.github.io/cli/api-key/?model=etsy%2Fshop-reviews#sdk) first. Choose one example. Live calls may use quota or credits.

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "etsy/shop-reviews", "shopName": "StudioStelleHD"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('etsy/shop-reviews', {'shopName': 'StudioStelleHD'})
print(result["output"] if result.get("output") is not None else result.get("outputs", result))
```

**TypeScript / JavaScript** · [Build the SDK](../../../sdk/typescript) and save as `example.mjs` in `sdk/typescript`. Run with `node example.mjs`.

```js
import { SandBase } from "./dist/index.js";

const result = await new SandBase().run("etsy/shop-reviews", {
  "shopName": "StudioStelleHD"
});
console.log(result.output ?? result.outputs ?? result);
```

**Go** · [Set up the Go module](../../../sdk/go) and save as `main.go`. Run with `go run .`.

```go
package main

import (
	"context"
	"encoding/json"
	"log"
	"os"
	"time"

	sandbase "github.com/sandbaseai/sandbase/sdk/go"
)

func main() {
	c, err := sandbase.NewClient("")
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 15*time.Minute)
	defer cancel()
	result, err := c.Run(ctx, "etsy/shop-reviews", sandbase.Params{
		"shopName": "StudioStelleHD",
	})
	if err != nil {
		log.Fatal(err)
	}
	if err := json.NewEncoder(os.Stdout).Encode(result); err != nil {
		log.Fatal(err)
	}
}
```

Same call via the path form: `POST /v1/api/etsy/shop-reviews` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `cursor` | string |  | Pagination cursor: pass the previous response's nextCursor; omit for the first page.  |
| `shopName` | string | yes | Etsy shop name, as in the shop URL (https://www.etsy.com/shop/<name>), e.g. StudioStelleHD. Etsy Search and Etsy Product return it as shopName.  |

## Details

This API retrieves feedback left by buyers on a specific Etsy storefront. It requires the shop name from the store URL and returns reviews starting with the most recent entries. Subsequent pages of reviews can be retrieved using cursor-based pagination.

### Use cases

- Monitor customer sentiment and common complaints across a competitor's storefront.
- Track buyer satisfaction ratings over time for specific product lines.
- Aggregate verified customer feedback and star ratings for display on an external dashboard.
- Identify top-performing items based on positive feedback volume.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/etsy/shop-reviews" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"shopName": "StudioStelleHD"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `shopName` | string | Yes | Etsy shop name, as in the shop URL (https://www.etsy.com/shop/<name>), e.g. StudioStelleHD. Etsy Search and Etsy Product return it as shopName. |
| `cursor` | string | No | Pagination cursor: pass the previous response's nextCursor; omit for the first page. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "data": {
    "items": [
      {
        "createdUtc": 1788912000,
        "listingId": "1527032389",
        "listingTitle": "Personalized Human Design Reading & Bodygraph Report (Digital Download)",
        "listingUrl": "https://www.etsy.com/listing/1527032389/personalized-human-design-reading",
        "rating": 5,
        "reviewId": "5188453108",
        "reviewer": "Morgen",
        "text": "This has been incredible! Definitely my favorite purchase of 2026 by far! It’s so well organized, loaded with information, aesthetically pleasing, and overal..."
      }
    ],
    "nextCursor": "cur_RS417x8bs_t8GK4AlxXpgA"
  },
  "found": true
}
```

### Response fields

| Field | Meaning |
|---|---|
| `found` | Indicates whether the shop exists and reviews were successfully retrieved. |
| `data.items[]` | List of review objects for the requested shop. |
| `data.items[].createdUtc` | Unix timestamp in seconds indicating when the review was submitted. |
| `data.items[].listingId` | Unique numerical identifier of the listing that was reviewed. |
| `data.items[].listingTitle` | Title of the product listing associated with the review. |
| `data.items[].listingUrl` | Web address of the product listing on Etsy. |
| `data.items[].rating` | Star rating left by the buyer, from 1 to 5. |
| `data.items[].reviewId` | Unique identifier for the review entry. |
| `data.items[].reviewer` | Display name of the buyer who left the feedback. |
| `data.items[].text` | Text content of the review. |

### Notes

- Provide the shop identifier found in the shop URL path (for example, StudioStelleHD from https://www.etsy.com/shop/StudioStelleHD).
- Leave cursor empty on the first request to fetch the most recent reviews.
- To paginate, pass the value of nextCursor into the cursor parameter of the following request.

### Pricing

Billed at the data source's reported cost for the call, at most $0.00203 per call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/etsy/shop-reviews.json`](../../../catalog/models/etsy/shop-reviews.json) · Store page: https://www.sandbase.ai/model/etsy/shop-reviews
