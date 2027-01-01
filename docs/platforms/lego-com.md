# LEGO.com API: 12 endpoints with pricing and code examples

Call 12 LEGO.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`lego/deals`](../models/lego/deals.md) | Find discounted LEGO sets (Black Friday, holiday or everyday sales) and gift-with-buy offers. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fdeals#inspect) |
| [`lego/find-stores`](../models/lego/find-stores.md) | Check in-store availability of a product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Ffind-stores#inspect) |
| [`lego/list-category`](../models/lego/list-category.md) | Browse a theme or category without a keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Flist-category#inspect) |
| [`lego/product`](../models/lego/product.md) | Detail for a product found through search, suggest or list_category, or a pasted lego.com product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fproduct#inspect) |
| [`lego/product-offers`](../models/lego/product-offers.md) | Check whether a specific set is on sale, until when, and which gifts come with it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fproduct-offers#inspect) |
| [`lego/reviews`](../models/lego/reviews.md) | Read what buyers say about a set found through search or product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Freviews#inspect) |
| [`lego/search`](../models/lego/search.md) | Start here when you know a keyword or set number. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fsearch#inspect) |
| [`lego/store`](../models/lego/store.md) | Detail for a store from store_directory or find_stores. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fstore#inspect) |
| [`lego/store-directory`](../models/lego/store-directory.md) | Enumerate stores or find a store's url_key by country; then call store for detail. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fstore-directory#inspect) |
| [`lego/store-event`](../models/lego/store-event.md) | Detail for an event from store_events or store.events. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fstore-event#inspect) |
| [`lego/store-events`](../models/lego/store-events.md) | Discover what is happening at LEGO Stores (classes, exclusives, celebrations); pass url_key to store_event for dates, rules and sign-up… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fstore-events#inspect) |
| [`lego/suggest`](../models/lego/suggest.md) | Resolve a vague or partial name into search terms or a product slug before calling search or product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=lego%2Fsuggest#inspect) |

## Quick start

[Preview `lego/deals` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=lego%2Fdeals) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "lego/deals"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
