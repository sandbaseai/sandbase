# Alibaba.com API: 19 endpoints with pricing and code examples

Call 19 Alibaba.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[Search Alibaba.com in the CLI catalog](https://sandbaseai.github.io/cli/catalog/#filters=q=platform%3A%22Alibaba.com%22) · Add keywords or filter by type and price. No API key required.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`alibaba-com/buying-request-detail`](../models/alibaba-com/buying-request-detail.md) | Retrieve full details for an Alibaba.com request for quotation (RFQ) using its RFQ page link or token. | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fbuying-request-detail#inspect) |
| [`alibaba-com/buying-requests`](../models/alibaba-com/buying-requests.md) | List buyer requests for quotation (RFQs) from Alibaba.com filtered by keyword, country, category, and date. | [$0.036 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fbuying-requests#inspect) |
| [`alibaba-com/categories`](../models/alibaba-com/categories.md) | List Alibaba.com product categories level by level, either from the root tier or under a specified parent category identifier. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fcategories#inspect) |
| [`alibaba-com/category-products`](../models/alibaba-com/category-products.md) | List products under a specific Alibaba.com category ID without using keyword queries. Filter results by price range, minimum order… | [$0.039729 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fcategory-products#inspect) |
| [`alibaba-com/customizable-products`](../models/alibaba-com/customizable-products.md) | List items from the Alibaba.com Fast Customization channel with low minimum order quantities and branding options, optionally filtered by… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fcustomizable-products#inspect) |
| [`alibaba-com/image-search`](../models/alibaba-com/image-search.md) | Search for visually similar Alibaba.com products using an image link or an existing product URL. | [$0.003834 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fimage-search#inspect) |
| [`alibaba-com/product-coupons`](../models/alibaba-com/product-coupons.md) | Get active discounts and promotional vouchers listed on an Alibaba.com product page using a product ID or product URL. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fproduct-coupons#inspect) |
| [`alibaba-com/product-detail`](../models/alibaba-com/product-detail.md) | Retrieve comprehensive product specifications, volume tiered pricing, supplier metrics, and SKU variations using an Alibaba.com product ID… | [$0.001188 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fproduct-detail#inspect) |
| [`alibaba-com/product-shipping`](../models/alibaba-com/product-shipping.md) | Get shipping rates, delivery times, and fulfillment methods for an Alibaba.com product delivered to a destination country. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fproduct-shipping#inspect) |
| [`alibaba-com/related-products`](../models/alibaba-com/related-products.md) | Retrieve recommended items associated with an Alibaba.com listing using a product identifier or page URL. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Frelated-products#inspect) |
| [`alibaba-com/reviews`](../models/alibaba-com/reviews.md) | List buyer reviews, star ratings, and seller replies for an Alibaba.com product. Takes a numeric product identifier or a product detail URL. | [$0.012 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Freviews#inspect) |
| [`alibaba-com/search`](../models/alibaba-com/search.md) | Search products on Alibaba.com using English keywords and optional attributes like price, minimum order quantity, or supplier… | [$0.002958 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fsearch#inspect) |
| [`alibaba-com/search-suggest`](../models/alibaba-com/search-suggest.md) | Get autocomplete suggestions and trending search keywords from Alibaba.com using an optional text prefix. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fsearch-suggest#inspect) |
| [`alibaba-com/shop-info`](../models/alibaba-com/shop-info.md) | Look up supplier profiles, factory verification badges, operational performance metrics, and product group trees for an Alibaba.com seller… | [$0.001437 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fshop-info#inspect) |
| [`alibaba-com/shop-products`](../models/alibaba-com/shop-products.md) | List products listed in a specific Alibaba.com seller store using the shop subdomain or URL. Results provide product identifiers, pricing… | [$0.020729 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fshop-products#inspect) |
| [`alibaba-com/shop-reviews`](../models/alibaba-com/shop-reviews.md) | List customer reviews left for an Alibaba.com seller across all its products using a store domain, store link, or company and seller… | [$0.028791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fshop-reviews#inspect) |
| [`alibaba-com/supplier-search`](../models/alibaba-com/supplier-search.md) | Search Alibaba.com sellers and suppliers by English product terms or company names. Returns shop profiles, ratings, verification badges,… | [$0.025917 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Fsupplier-search#inspect) |
| [`alibaba-com/top-suppliers`](../models/alibaba-com/top-suppliers.md) | List ranked Alibaba.com suppliers within a specific leaf category based on recent sales performance or buyer counts. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=alibaba-com%2Ftop-suppliers#inspect) |
| [`alibaba/search`](../models/alibaba/search.md) | Search Alibaba by keyword and get up to 25 wholesale listings (title, price range, minimum order, and supplier) in one normalized response. | [variable (reference: $0.00231)](https://sandbaseai.github.io/cli/?model=alibaba%2Fsearch#inspect) |

## Quick start

[Preview `alibaba-com/buying-request-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=alibaba-com%2Fbuying-request-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alibaba-com/buying-request-detail", "url": "https://sourcing.alibaba.com/rfq/rfq_detail.htm?p=ID1C58axw--dW5fGfTM4AnPnQlJKruyA7W9eWW0lDlPCxBo5fvCRJRR8GiNbwzLZRRn"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
