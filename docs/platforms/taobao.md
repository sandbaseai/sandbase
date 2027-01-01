# Taobao API: 12 endpoints with pricing and code examples

Call 12 Taobao endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`taobao/category-products`](../models/taobao/category-products.md) | List the top 20 items featured on a Taobao category page using a category identifier or page link. | [$0.028791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=taobao%2Fcategory-products#inspect) |
| [`taobao/item-sales`](../models/taobao/item-sales.md) | Get the 30-day sales count for a specific Taobao item using its product ID. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fitem-sales#inspect) |
| [`taobao/item/description-images`](../models/taobao/item/description-images.md) | Get the description HTML and the list of description images for a Taobao or Tmall product by item ID, for catalog preparation and listing… | [$0.021429 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fitem%2Fdescription-images#inspect) |
| [`taobao/item/detail`](../models/taobao/item/detail.md) | Get a Taobao or Tmall product by item ID: title, images, price, SKU options, delivery and seller details. | [$0.021429 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fitem%2Fdetail#inspect) |
| [`taobao/item/detail-v2`](../models/taobao/item/detail-v2.md) | Get a Taobao or Tmall product by item ID: title, images, video, prices, attributes, SKU options with stock, shop and shipping origin.… | [$0.02 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fitem%2Fdetail-v2#inspect) |
| [`taobao/item/questions`](../models/taobao/item/questions.md) | Get buyer questions and answers for a Taobao or Tmall product by item ID, page by page. | [$0.021429 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fitem%2Fquestions#inspect) |
| [`taobao/item/reviews`](../models/taobao/item/reviews.md) | Get Taobao and Tmall product reviews by item ID with pagination, sorted by latest or default, for customer feedback analysis. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fitem%2Freviews#inspect) |
| [`taobao/search/items`](../models/taobao/search/items.md) | Search Taobao and Tmall products by keyword with titles, prices, images, sales and shop info. Sort by sales or price, filter to Tmall only… | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fsearch%2Fitems#inspect) |
| [`taobao/shop-item-list`](../models/taobao/shop-item-list.md) | Get products from a Taobao or Tmall shop using both seller or user ID and shop ID, with page-based pagination and sorting by sales, new… | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fshop-item-list#inspect) |
| [`taobao/shop/detail`](../models/taobao/shop/detail.md) | Get a Taobao or Tmall shop's homepage info, shop categories and default product listing by seller ID and shop ID. Use the category IDs to… | [$0.021429 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fshop%2Fdetail#inspect) |
| [`taobao/shop/items`](../models/taobao/shop/items.md) | List products in a Taobao or Tmall shop by seller ID and shop ID, with optional keyword search, shop-category filter, sorting and… | [$0.021429 per call](https://sandbaseai.github.io/cli/?model=taobao%2Fshop%2Fitems#inspect) |
| [`taobao/trending-searches`](../models/taobao/trending-searches.md) | List trending search queries from the Taobao home page search box, with an optional limit parameter to cap the number of returned results. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=taobao%2Ftrending-searches#inspect) |

## Quick start

[Preview `taobao/category-products` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=taobao%2Fcategory-products) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "taobao/category-products", "category_id": "50005050"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
