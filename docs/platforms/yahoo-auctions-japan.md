# Yahoo! Auctions Japan API: 9 endpoints with pricing and code examples

Call 9 Yahoo! Auctions Japan endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`yahoo-auctions-jp/category-facets`](../models/yahoo-auctions-jp/category-facets.md) | To discover category ids to pass to search, or to see brand and price distribution for a category or keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fcategory-facets#inspect) |
| [`yahoo-auctions-jp/compare-market-price`](../models/yahoo-auctions-jp/compare-market-price.md) | Compound endpoint that identifies active listings priced significantly below the 180-day market average (less than 80% of average). | [$0.03 per call](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fcompare-market-price#inspect) |
| [`yahoo-auctions-jp/completed-listing-evidence`](../models/yahoo-auctions-jp/completed-listing-evidence.md) | Read the public Yahoo Auctions item page for one listing and return the price, timing and status facts exactly as the page states them,… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fcompleted-listing-evidence#inspect) |
| [`yahoo-auctions-jp/item`](../models/yahoo-auctions-jp/item.md) | Full detail for an auction id from search or a pasted auctions.yahoo.co.jp / page.auctions.yahoo.co.jp listing URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fitem#inspect) |
| [`yahoo-auctions-jp/search`](../models/yahoo-auctions-jp/search.md) | Start here to find auction ids (then call item) or to get sold-price history for a keyword. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fsearch#inspect) |
| [`yahoo-auctions-jp/search-completed-listings`](../models/yahoo-auctions-jp/search-completed-listings.md) | Search completed/sold listings to get historical market price data. Returns items with final sold prices and 180-day market statistics… | [$0.03 per call](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fsearch-completed-listings#inspect) |
| [`yahoo-auctions-jp/search-listings`](../models/yahoo-auctions-jp/search-listings.md) | Search active auction and fixed-price listings by keyword and category. | [$0.03 per call](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fsearch-listings#inspect) |
| [`yahoo-auctions-jp/seller`](../models/yahoo-auctions-jp/seller.md) | After search or item returned a seller user_id and you need the seller's rating or profile. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fseller#inspect) |
| [`yahoo-auctions-jp/suggest`](../models/yahoo-auctions-jp/suggest.md) | Before search when the exact Japanese term is unknown; an unknown prefix legitimately returns no keywords. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=yahoo-auctions-jp%2Fsuggest#inspect) |

## Quick start

[Preview `yahoo-auctions-jp/category-facets` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=yahoo-auctions-jp%2Fcategory-facets) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yahoo-auctions-jp/category-facets"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
