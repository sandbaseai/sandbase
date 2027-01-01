# JD.com API: 15 endpoints with pricing and code examples

Call 15 JD.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`jd/answers`](../models/jd/answers.md) | List all user and seller answers for a specific question on JD.com using its question ID. | [$0.003666 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=jd%2Fanswers#inspect) |
| [`jd/hot-search-words`](../models/jd/hot-search-words.md) | Get real-time trending search keywords on JD.com, either platform-wide or filtered by a specific seed term. | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=jd%2Fhot-search-words#inspect) |
| [`jd/item/comments`](../models/jd/item/comments.md) | Get paginated customer comments for a JD.com product by item ID, for buyer feedback and product quality research. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=jd%2Fitem%2Fcomments#inspect) |
| [`jd/item/description-images`](../models/jd/item/description-images.md) | Get the description images and product attributes of a JD.com product by item ID. | [$0.021429 per call](https://sandbaseai.github.io/cli/?model=jd%2Fitem%2Fdescription-images#inspect) |
| [`jd/item/detail`](../models/jd/item/detail.md) | Get a JD.com product by item ID: title, price, promotion price, brand, shop and images. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=jd%2Fitem%2Fdetail#inspect) |
| [`jd/item/price`](../models/jd/item/price.md) | Get current JD.com prices for up to 10 product IDs in one call; pass the IDs comma-separated. One call costs the same for 1 or 10 IDs. | [$0.021429 per call](https://sandbaseai.github.io/cli/?model=jd%2Fitem%2Fprice#inspect) |
| [`jd/product-review-overview`](../models/jd/product-review-overview.md) | Get aggregate review metrics, rating scores, and feedback volume labels for a JD.com product using its item ID or page URL. | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=jd%2Fproduct-review-overview#inspect) |
| [`jd/products-category`](../models/jd/products-category.md) | List the public three-level product category hierarchy from JD.com. Accepts an optional parameter to restrict the count of top-level… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=jd%2Fproducts-category#inspect) |
| [`jd/question-answers`](../models/jd/question-answers.md) | Get seller answers submitted for a specific question on a JD.com product using the item ID and question ID. | [$0.003666 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=jd%2Fquestion-answers#inspect) |
| [`jd/questions`](../models/jd/questions.md) | Get user-submitted questions and community or seller answers for a specific JD.com product using its item ID. Retrieve question details,… | [$0.003666 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=jd%2Fquestions#inspect) |
| [`jd/search-suggest`](../models/jd/search-suggest.md) | Get keyword autocomplete suggestions from the JD.com search box based on a text prompt. Returns recommended search phrases ordered by… | [$0.0045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=jd%2Fsearch-suggest#inspect) |
| [`jd/search/items`](../models/jd/search/items.md) | Search JD.com products by keyword with item IDs, titles, images, categories and shop names, with page-based pagination. | [$0.021429 per call](https://sandbaseai.github.io/cli/?model=jd%2Fsearch%2Fitems#inspect) |
| [`jd/shop-info`](../models/jd/shop-info.md) | Retrieve store metadata, follower metrics, and operational status for a JD.com merchant using a shop ID or storefront URL. | [$0.003666 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=jd%2Fshop-info#inspect) |
| [`jd/shop/items`](../models/jd/shop/items.md) | List products from a JD.com shop by shop ID, page by page, to collect item IDs for follow-up lookups. | [$0.028571 per call](https://sandbaseai.github.io/cli/?model=jd%2Fshop%2Fitems#inspect) |
| [`jd/skus`](../models/jd/skus.md) | List all SKU variants, inventory levels, and prices for a JD.com product using an item ID or product link. | [$0.003666–$0.3666 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=jd%2Fskus#inspect) |

## Quick start

[Preview `jd/answers` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=jd%2Fanswers) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jd/answers", "question_id": "101942965"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
