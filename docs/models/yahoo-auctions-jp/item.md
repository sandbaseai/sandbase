# Yahoo Auctions Japan Item API: pricing, parameters and code examples

`yahoo-auctions-jp/item` · data API · Yahoo! Auctions Japan · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Full detail for an auction id from search or a pasted auctions.yahoo.co.jp / page.auctions.yahoo.co.jp listing URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "auction_id": "b1247722169",
  "bid_count": 1,
  "bidder_count": 1,
  "brand_path": [
    {
      "id": 101345,
      "name": "ニコン"
    }
  ],
  "buy_now_price": 24000,
  "category_path": [
    {
      "id": 0,
      "name": "オークション"
    }
  ],
  "charge_for_shipping": "winner",
  "condition": "目立った傷や汚れなし",
  "country": "JP",
  "currency": "JPY",
  "description_html": "ニコンFマウント用広角ズーム<SPAN STYLE=\" \">レンズ&nbsp;「AF-S NIKKOR 18-35mm f/3.5-4.5G ED」&nbsp;です。</SPAN><DIV>フルサイズようのレンズですが、ＡＰＳーＣフォーマットのカメラにも装着しても<SPAN STYLE=\" \">軽量なので取り回し...",
  "description_text": "ニコンFマウント用広角ズームレンズ 「AF-S NIKKOR 18-35mm f/3.5-4.5G ED」 です。\nフルサイズようのレンズですが、ＡＰＳーＣフォーマットのカメラにも装着しても軽量なので取り回しは良いです。\n外観目立つキズや打痕、塗装剥がれ、スレ等ありません。\nレンズ内も、キズ、カビ、クモリ等なく、...",
  "end_time": "2026-10-10T00:01:19+09:00",
  "highest_bidders_total": 1,
  "images": [
    {
      "height": 696,
      "thumbnail_url": "https://auc-pctr.c.yimg.jp/i/auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0210/user/f84677dcdc16b2417d018d167862b960fee70a2cb17cc77776a005db...",
      "url": "https://auctions.c.yimg.jp/images.auctions.yahoo.co.jp/image/dr000/auc0210/user/f84677dcdc16b2417d018d167862b960fee70a2cb17cc77776a005db16825ea8/i-img1200x69...",
      "width": 1200
    }
  ],
  "init_price": 22000,
  "is_automatic_extension": false,
  "is_early_closing": true,
  "is_fleamarket": false,
  "is_offer": false,
  "is_worldwide_delivery": false,
  "left_time_seconds": -3534071.796,
  "observed_at_ms": 1795092150894,
  "payment": {
    "credit_card": true,
    "net_bank": true,
    "paypay": true
  },
  "price": 24000,
  "qa": {
    "answered": 0,
    "unanswered": 0
  },
  "quantity": 1,
  "related_items": null,
  "seller": {
    "display_name": "ois********",
    "good_rating": "99.5%",
    "is_ekyc_verified": false,
    "is_store": false,
    "listings_url": "https://auctions.yahoo.co.jp/seller/9jcQUKebFGczJZLsPU7wMH4WLBWWZ?user_type=c",
    "prefecture": "群馬県",
    "prefecture_code": "10",
    "rating_count": 1970,
    "user_id": "9jcQUKebFGczJZLsPU7wMH4WLBWWZ"
  },
  "ship_schedule": "支払い手続きから1～2日で発送",
  "shipping": {
    "methods": [
      {
        "id": "YAMATO_TAKKYUBIN_EASY",
        "is_flat_fee": false,
        "is_official_delivery": true,
        "name": "おてがる配送宅急便"
      }
    ],
    "size": "TO_60CM",
    "weight": "TO_2KG"
  },
  "shipping_fees": null,
  "start_time": "2026-10-09T19:30:32+09:00",
  "status": "closed",
  "tax_rate": null,
  "title": "ニコンレンズ「AF-S NIKKOR 18-35mm f/3.5-4.5G ED」美品",
  "url": "https://auctions.yahoo.co.jp/jp/auction/b1247722169",
  "watch_count": 1
}
```

### Notes

- Data comes from Yahoo Auctions Japan and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/yahoo-auctions-jp/item.json`](../../../catalog/models/yahoo-auctions-jp/item.json) · Store page: https://www.sandbase.ai/model/yahoo-auctions-jp/item
