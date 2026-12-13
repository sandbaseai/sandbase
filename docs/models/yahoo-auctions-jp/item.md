# Yahoo Auctions Japan Item API: pricing, parameters and code examples

`yahoo-auctions-jp/item` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Full detail for an auction id from search or a pasted auctions.yahoo.co.jp / page.auctions.yahoo.co.jp listing URL.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-auctions-jp/item"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-auctions-jp/item', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("yahoo-auctions-jp/item", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "yahoo-auctions-jp/item", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/yahoo-auctions-jp/item` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Listing URL on auctions.yahoo.co.jp or page.auctions.yahoo.co.jp (/jp/auction/{id}). Provide either auction_id or url.  |
| `auction_id` | string |  | Auction id, e.g. f1247784520. Yahoo! Flea Market ids from search rows with is_fleamarket_item true (z-prefixed) are not auctions listings and answer invalid_input (fleamarket_listing) with the listing's flea-market…  |
| `include_related` | boolean |  | Also fetch up to 10 related listings the site recommends for this item.  |
| `shipping_prefecture_code` | number |  | JIS prefecture code (13 = Tokyo). When given, shipping_fees lists the methods and fees to that prefecture.  |

## Details

One Yahoo! Auctions listing by auction id or listing URL: title, status (open|closed), current/final price, buy-now price, bids, times, condition, description, images, category and brand paths, seller profile and rating, shipping methods and payment options. Optionally adds the shipping fee table for a destination prefecture and related listings.

### When to use

Full detail for an auction id from search or a pasted auctions.yahoo.co.jp / page.auctions.yahoo.co.jp listing URL.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-auctions-jp/item" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `auction_id` | string | No | Auction id, e.g. f1247784520. Yahoo! Flea Market ids from search rows with is_fleamarket_item true (z-prefixed) are not auctions listings and answer invalid_input (fleamarket_listing) with the listing's flea-market URL. Pattern: ^[a-z]?[0-9]{6,12}$. |
| `include_related` | boolean | No | Also fetch up to 10 related listings the site recommends for this item. |
| `shipping_prefecture_code` | number | No | JIS prefecture code (13 = Tokyo). When given, shipping_fees lists the methods and fees to that prefecture. |
| `url` | string | No | Listing URL on auctions.yahoo.co.jp or page.auctions.yahoo.co.jp (/jp/auction/{id}). Provide either auction_id or url. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "193f41c3a4413ed13349e1517c80588ac4563b20f67c81b8a60794b37ca90386",
      "capability": "listings/item",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide exactly one of auction_id or url",
        "status": 400
      },
      "feedbackRef": "aqIEsf7fSzy",
      "feedbackToken": "v1.WyIxOTNmNDFjM2E0NDEzZWQxMzM0OWUxNTE3YzgwNTg4YWM0NTYzYjIwZjY3YzgxYjhhNjA3OTRiMzdjYTkwMzg2IiwiYXVjdGlvbnMteWFob28tY28tanAiLCJsaXN0aW5ncy9pdGVtIiwxNzk3MTY3Nz...",
      "provider": "auctions-yahoo-co-jp",
      "providerRequestId": "24ff5676-d0d9-4db7-bc34-82bbc835b7bd",
      "workflowRunId": "24ff5676-d0d9-4db7-bc34-82bbc835b7bd"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from Yahoo Auctions Japan through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-auctions-jp/item.json`](../../../catalog/models/yahoo-auctions-jp/item.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/item
