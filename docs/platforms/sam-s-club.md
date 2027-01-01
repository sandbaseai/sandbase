# Sam's Club API: 7 endpoints with pricing and code examples

Call 7 Sam's Club endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`sams-club/product`](../models/sams-club/product.md) | Fetch a SamsClub.com product by URL and get title, member price, stock, brand, model, UPC, rating, description, and images in one… | [variable (reference: $0.00319)](https://sandbaseai.github.io/cli/?model=sams-club%2Fproduct#inspect) |
| [`sams-club/search`](../models/sams-club/search.md) | Search SamsClub.com by keyword with optional sort, price-range, and page filters and get title, member price, stock, and rating for each… | [variable (reference: $0.00319)](https://sandbaseai.github.io/cli/?model=sams-club%2Fsearch#inspect) |
| [`samsclub/browse`](../models/samsclub/browse.md) | Walk a category (id from a product's `category_path` URL, a breadcrumb or a `/browse/` link) page by page. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=samsclub%2Fbrowse#inspect) |
| [`samsclub/club`](../models/samsclub/club.md) | Details and hours of one club by its number (the `club_id` in `product.location` or a `/club/<id>` URL). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=samsclub%2Fclub#inspect) |
| [`samsclub/reviews`](../models/samsclub/reviews.md) | Read what members say about an item; page through with `page`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=samsclub%2Freviews#inspect) |
| [`samsclub/search`](../models/samsclub/search.md) | Find Sam's Club products by keyword and pick a `us_item_id` for `product` or `reviews`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=samsclub%2Fsearch#inspect) |
| [`samsclub/suggest`](../models/samsclub/suggest.md) | Expand a short term into the site's own search phrases, or jump straight to a product URL for `product`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=samsclub%2Fsuggest#inspect) |

## Quick start

[Preview `sams-club/product` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sams-club%2Fproduct) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sams-club/product", "url": "https://www.samsclub.com/ip/Bounty-Select-A-Size-2-Ply-Paper-Towels-12-Rolls-110-sheets-roll/18040450426"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
