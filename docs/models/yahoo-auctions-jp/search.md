# Yahoo Auctions Japan Search API: pricing, parameters and code examples

`yahoo-auctions-jp/search` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Start here to find auction ids (then call item) or to get sold-price history for a keyword.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-auctions-jp/search"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('yahoo-auctions-jp/search', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("yahoo-auctions-jp/search", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "yahoo-auctions-jp/search", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/yahoo-auctions-jp/search` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Site sort key. Default -RANKING for OPEN and -END_TIME for CLOSED.  |
| `limit` | number |  | Limit.  |
| `query` | string |  | Keyword query (Japanese or Latin text).  |
| `offset` | number |  | Result offset; pass next_offset from the previous page.  |
| `status` | string |  | OPEN = live auctions; CLOSED = ended auctions (sold-price history, statistics included).  |
| `max_price` | number |  | Maximum current price in JPY.  |
| `min_price` | number |  | Minimum current price in JPY.  |
| `seller_id` | string |  | Seller aucUserId as returned in items[].seller.user_id or item.seller.user_id. Pattern: ^[A-Za-z0-9_-]{1,40}$.  |
| `conditions` | array |  | Item condition codes (NEW, USED10 unused-like ... USED80 heavily used).  |
| `category_id` | number |  | Yahoo! Auctions category id (0 = all). Ids come from category_facets or from item/search category_path.  |
| `buy_now_only` | boolean |  | Only fixed-price (即決) listings.  |
| `seller_types` | array |  | Seller kinds to include, the site's 出品者 filter: AUC_STORE (Yahoo! Auctions stores), AUCTION (individual Yahoo! Auctions sellers), FLEAMARKET (Yahoo! Flea Market cross-listings). Default: all three, as the site's result…  |
| `free_shipping` | boolean |  | Only listings with free shipping.  |

## Details

This API searches Yahoo! Auctions Japan listings by keyword query, category ID, or seller ID, returning active items or ended listings with final sold prices. It requires at least one identifier among `query`, `category_id`, or `seller_id` to execute a search. Listings can include both standard auctions and Yahoo! Flea Market cross-listings depending on configured seller filters.

### Use cases

- Look up active auction IDs by keyword to fetch full details using the item API.
- Retrieve historical closed listings to calculate average resale prices for specific equipment.
- Monitor newly published listings from a specific seller ID.
- Filter fixed-price listings across specific category IDs within target price boundaries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-auctions-jp/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "nikon f3"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `buy_now_only` | boolean | No | Only fixed-price (即決) listings. |
| `category_id` | number | No | Yahoo! Auctions category id (0 = all). Ids come from category_facets or from item/search category_path. |
| `conditions` | array<string> | No | Item condition codes (NEW, USED10 unused-like ... USED80 heavily used). |
| `free_shipping` | boolean | No | Only listings with free shipping. |
| `limit` | number | No | Limit. |
| `max_price` | number | No | Maximum current price in JPY. |
| `min_price` | number | No | Minimum current price in JPY. |
| `offset` | number | No | Result offset; pass next_offset from the previous page. |
| `query` | string | No | Keyword query (Japanese or Latin text). |
| `seller_id` | string | No | Seller aucUserId as returned in items[].seller.user_id or item.seller.user_id. Pattern: ^[A-Za-z0-9_-]{1,40}$. |
| `seller_types` | array<string> | No | Seller kinds to include, the site's 出品者 filter: AUC_STORE (Yahoo! Auctions stores), AUCTION (individual Yahoo! Auctions sellers), FLEAMARKET (Yahoo! Flea Market cross-listings). Default: all three, as the site's result page does. ["AUC_STORE", "AUCTION"] restricts rows, total and CLOSED statistics to Yahoo! Auctions listings. |
| `sort` | string | No | Site sort key. Default -RANKING for OPEN and -END_TIME for CLOSED. |
| `status` | string | No | OPEN = live auctions; CLOSED = ended auctions (sold-price history, statistics included). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "category_id": 0,
  "count": 20,
  "country": "JP",
  "currency": "JPY",
  "items": [
    {
      "auction_id": "t1256078676",
      "bid_count": 2,
      "brand_id": null,
      "buy_now_price": null,
      "category": {
        "id": 23760,
        "name": "その他"
      },
      "category_path": [
        {
          "id": 0,
          "name": "オークション"
        }
      ],
      "condition": "USED20",
      "end_time": "2026-12-15T22:26:24+09:00",
      "image_url": "https://auc-pctr.c.yimg.jp/i/auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0212/user/337500e56cc9a183e059a88db5bea373e9ae8eb92d69f393d04f5240...",
      "is_fixed_price": false,
      "is_fleamarket_item": false,
      "is_free_shipping": false,
      "prefecture_code": "27",
      "price": 30300,
      "seller": {
        "good_rating": "99.9%",
        "is_store": false,
        "user_id": "FT4dYK6qzNPSPHjJPn83aqoU7Cxuw"
      },
      "shipping_fee": null,
      "start_time": "2026-12-13T17:27:06+09:00",
      "title": "ニコン Nikon F3用 DW-3 ウエストレベルファインダー 元箱 　美品",
      "url": "https://auctions.yahoo.co.jp/jp/auction/t1256078676",
      "watch_count": 10
    }
  ],
  "limit": 20,
  "next_offset": 20,
  "observed_at_ms": 1797262560633,
  "offset": 0,
  "query": "nikon f3",
  "rewritten_query": null,
  "seller_id": null,
  "sort": "-RANKING",
  "statistics": null,
  "status": "OPEN",
  "total": 7371
}
```

### Response fields

| Field | Meaning |
|---|---|
| `items[].auction_id` | Unique listing identifier for the auction or flea market item. |
| `items[].price` | Current bid price or final winning bid in JPY integer units. |
| `items[].buy_now_price` | Direct purchase price in JPY integers if buy-now is available, otherwise null. |
| `items[].end_time` | Auction scheduled closing timestamp formatted as an ISO 8601 string with JST (+09:00) timezone offset. |
| `items[].is_fleamarket_item` | Boolean indicating whether the item is cross-listed from Yahoo! Flea Market rather than a native auction. |
| `items[].condition` | Condition classification code ranging from NEW to various tiers of USED (such as USED20 or USED40). |
| `items[].seller.user_id` | Identifier token for the listing seller. |
| `next_offset` | Starting integer offset to pass into the offset parameter for the next page of results. |
| `rewritten_query` | Fallback query applied when the original keywords return no exact matches; null when direct matches exist. |
| `total` | Total count of matching listings found across the entire search result set. |

### Notes

- Pagination uses `offset` and `limit`, with the cursor for the next batch returned in `next_offset`.
- To exclude Yahoo! Flea Market cross-listings and focus purely on auctions, set `seller_types` to `["AUC_STORE", "AUCTION"]`.
- When `status` is set to `CLOSED`, the response returns historical ended auctions and populates the `statistics` field with sold-price metrics.
- Obtain target category identifiers using [yahoo-auctions-jp/category-facets](/apis/yahoo-auctions-jp/category-facets), or inspect individual listing details via [yahoo-auctions-jp/item](/apis/yahoo-auctions-jp/item).
- Data comes from Yahoo Auctions Japan and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-auctions-jp/search.json`](../../../catalog/models/yahoo-auctions-jp/search.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/search
