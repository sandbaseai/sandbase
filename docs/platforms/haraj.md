# Haraj API: 5 endpoints with pricing and code examples

Call 5 Haraj endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`haraj-com-sa/category-counts`](../models/haraj-com-sa/category-counts.md) | Comparing cities before a search, or sizing a category. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=haraj-com-sa%2Fcategory-counts#inspect) |
| [`haraj-com-sa/filter-values`](../models/haraj-com-sa/filter-values.md) | Before a search that needs a category or city name you do not have. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=haraj-com-sa%2Ffilter-values#inspect) |
| [`haraj-com-sa/listing`](../models/haraj-com-sa/listing.md) | Checking one ad found with search or pasted as a haraj.com.sa link: is it still up, what does the seller ask, and what have buyers offered… | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=haraj-com-sa%2Flisting#inspect) |
| [`haraj-com-sa/search`](../models/haraj-com-sa/search.md) | Finding or pricing used vehicles, motorcycles, goods, property, services or business offers in Saudi Arabia. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=haraj-com-sa%2Fsearch#inspect) |
| [`haraj-com-sa/seller-ads`](../models/haraj-com-sa/seller-ads.md) | Seeing everything one advertiser offers, or checking which cities they advertise in. | [variable (reference: $0.004)](https://sandbaseai.github.io/cli/?model=haraj-com-sa%2Fseller-ads#inspect) |

## Quick start

[Preview `haraj-com-sa/category-counts` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=haraj-com-sa%2Fcategory-counts) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "haraj-com-sa/category-counts", "category": "خدمات قانونية"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
