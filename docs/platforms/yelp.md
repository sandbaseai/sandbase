# Yelp API: 3 endpoints with pricing and code examples

Call 3 Yelp endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 1 endpoint with a shared daily allowance](../browse/free-quota.md#quota-yelp) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`yelp/place`](../models/yelp/place.md) | Get a Yelp business by place ID or alias with rating, review count, categories, hours, address, phone, website, amenities and menu. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=yelp%2Fplace#inspect) |
| [`yelp/reviews`](../models/yelp/reviews.md) | Public reviews of a Yelp business by place ID: rating, text, date and reviewer, with paging and sorting. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=yelp%2Freviews#inspect) |
| [`yelp/search`](../models/yelp/search.md) | Search Yelp businesses by keyword and location: name, rating, review count, price level, categories and address. | [$0.00015 per call](https://sandbaseai.github.io/cli/?model=yelp%2Fsearch#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=yelp%2Fsearch) |

## Quick start

[Preview `yelp/place` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=yelp%2Fplace) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "yelp/place", "place_id": "arabica-brooklyn"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
