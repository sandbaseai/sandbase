# Taobao Product Details V2 API: pricing, parameters and code examples

`taobao/item/detail-v2` · data API · Taobao · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.02 per call · **Modes:** sync

Get a Taobao or Tmall product by item ID: title, images, video, prices, attributes, SKU options with stock, shop and shipping origin. Works for items that Taobao Product Details does not support.

## Pricing

- **$0.02 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taobao/item/detail-v2", "itemId": "920640959876"}'
```

**Python** ([sdk/python](../../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('taobao/item/detail-v2', {'itemId': '920640959876'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("taobao/item/detail-v2", {
  "itemId": "920640959876"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "taobao/item/detail-v2", sandbase.Params{
	"itemId": "920640959876",
})
```

Same call via the path form: `POST /v1/api/taobao/item/detail-v2` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `itemId` | string | yes | Unique product identifier on Taobao/Tmall (item ID).  |

## Details

Returns the details of one Taobao or Tmall product: title, main images, video, prices, attributes, SKU options with stock, shop info and shipping origin. It needs one input, the product `itemId`.

Use this API when [Taobao Product Details](/apis/taobao/item/detail) returns an error for an item. Some Tmall items are not supported by that API but are returned here. The two APIs return different response formats.

### Use cases

- Track the sale price and original price of each SKU of a listing.
- Check stock per SKU before placing a sourcing order.
- Build a product page with the title, main images, video and attributes of an item.
- Match a product to its shop using `shop_info.shop_id` and `shop_info.shop_name`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/taobao/item/detail-v2" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"itemId": "925329371469"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `itemId` | string | Yes | Unique product identifier on Taobao/Tmall (item ID). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "item_id": 925329371469,
  "product_url": "https://detail.tmall.com/item.htm?id=925329371469",
  "title": "美格泰苏糖酸镁头痛成人女士补镁片刘国松国产儿童旗舰店补充剂",
  "main_imgs": [
    "https://img.alicdn.com/imgextra/i3/2928278102/O1CN01JAxqiL29im4Xo6k29_!!4611686018427386…"
  ],
  "video_url": "https://cloud.video.taobao.com/play/u/3356902309/p/2/e/6/t/1/544143070438.mp4",
  "currency": "CNY",
  "price_info": {
    "price": "152.00",
    "origin_price": null
  },
  "category_id": 125038023,
  "product_props": [
    {
      "品牌": "Magtein/美格泰"
    }
  ],
  "delivery_info": {
    "area_from": ["广东省"],
    "area_id": "",
    "postage": ""
  },
  "shop_info": {
    "shop_id": 163215406,
    "seller_id": 2928278102,
    "shop_name": "阿里健康大药房",
    "shop_url": "https://shop163215406.taobao.com"
  },
  "sku_props": [
    {
      "pid": "1627207",
      "prop_name": "颜色分类",
      "values": [
        {
          "vid": "3232483",
          "name": "一盒装（60粒）【专利L-苏糖酸镁】",
          "imageUrl": "https://img.alicdn.com/imgextra/i1/2928278102/O1CN01a62a8d29im6CvCe6M_!!2928278102.jpg"
        }
      ]
    }
  ],
  "skus": [
    {
      "skuid": "5807435681062",
      "sale_price": "152.00",
      "origin_price": "324.00",
      "stock": 200,
      "props_ids": "1627207:3232483",
      "props_names": "颜色分类:一盒装（60粒）【专利L-苏糖酸镁】"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `title` / `product_url` | Product title and product page link. |
| `main_imgs[]` / `video_url` | Main image URLs and the product video URL. |
| `price_info.price` / `price_info.origin_price` | Displayed price and original price of the item, as strings in `currency`. |
| `product_props[]` | Product attributes. Each entry is an object with one attribute name and its value, such as brand. |
| `sku_props[]` | The option groups, such as color or bundle type. Each group has a `pid`, a `prop_name` and a list of `values` with `vid`, `name` and sometimes `imageUrl`. |
| `skus[]` | One row per SKU combination with `skuid`, `sale_price`, `origin_price`, `stock`, `props_ids` and `props_names`. |
| `shop_info` | Shop ID, seller ID, shop name and shop page link. |
| `delivery_info.area_from` / `delivery_info.postage` | Shipping origin and postage. |

### Notes

- Use the number in the product page URL (`item.htm?id=...`) as `itemId`.
- `props_ids` is a list of `pid:vid` pairs joined by `;`. Match them to `sku_props[].pid` and `sku_props[].values[].vid` to find the option names, or read `props_names` directly.
- Some fields can be `null` or empty for a given item, such as `comment_count`, `root_category_id`, `price_info.origin_price` and `delivery_info.postage`.
- This API does not return description images. Use [Taobao Product Description Images](/apis/taobao/item/description-images) for those.

### Pricing

$0.02 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/taobao/item/detail-v2.json`](../../../../catalog/models/taobao/item/detail-v2.json) · Store page: https://www.sandbase.ai/model/taobao/item/detail-v2
