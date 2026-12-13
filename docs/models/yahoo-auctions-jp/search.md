# Yahoo Auctions Japan Search API: pricing, parameters and code examples

`yahoo-auctions-jp/search` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find auction ids (then call item) or to get sold-price history for a keyword.

## Pricing

- **$0.01 per call** (USD)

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

Search Yahoo! Auctions Japan listings by keyword, category and/or seller. status OPEN lists live auctions; status CLOSED lists ended auctions with their final price and adds avg/min/max sold-price statistics for the whole result set. Like the site's own result page, rows include Yahoo! Flea Market (Yahoo!フリマ) cross-listings (is_fleamarket_item true, z-prefixed ids) unless seller_types narrows the seller kinds: pass ["AUC_STORE", "AUCTION"] for Yahoo! Auctions listings only, so total, items and statistics cover auctions only. When no listing matches the whole query the site answers listings matching only some of its keywords and rewritten_query is set (null for real matches); check it before trusting total or statistics. Prices are JPY integers, times are JST (+09:00) ISO strings, text is Japanese.

### When to use

Start here to find auction ids (then call item) or to get sold-price history for a keyword. Provide at least one of query, category_id or seller_id.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/yahoo-auctions-jp/search" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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
  "alexandria": [
    {
      "alexandriaId": "a3ddfe4b1d3a301384490591b8dfebaddd5b18c16bce0d2023c52885b09b4288",
      "capability": "listings/search",
      "error": {
        "code": "invalid_option",
        "message": "The workflow rejected these input options: provide at least one of query, category_id or seller_id",
        "status": 400
      },
      "feedbackRef": "an9fXNHazA5",
      "feedbackToken": "v1.WyJhM2RkZmU0YjFkM2EzMDEzODQ0OTA1OTFiOGRmZWJhZGRkNWIxOGMxNmJjZTBkMjAyM2M1Mjg4NWIwOWI0Mjg4IiwiYXVjdGlvbnMteWFob28tY28tanAiLCJsaXN0aW5ncy9zZWFyY2giLDE3OTcxNj...",
      "provider": "auctions-yahoo-co-jp",
      "providerRequestId": "cdd29bf6-c831-4f7c-a697-9f6d790b8cfb",
      "workflowRunId": "cdd29bf6-c831-4f7c-a697-9f6d790b8cfb"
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
Machine-readable: [`catalog/models/yahoo-auctions-jp/search.json`](../../../catalog/models/yahoo-auctions-jp/search.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/search
