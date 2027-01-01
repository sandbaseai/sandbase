# Olive Young API: 6 endpoints with pricing and code examples

Call 6 Olive Young endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`oliveyoung-co-kr/popular-keywords`](../models/oliveyoung-co-kr/popular-keywords.md) | Trending search terms on Olive Young Korea; feed them to search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oliveyoung-co-kr%2Fpopular-keywords#inspect) |
| [`oliveyoung-co-kr/product`](../models/oliveyoung-co-kr/product.md) | After search, or when given an oliveyoung.co.kr product URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oliveyoung-co-kr%2Fproduct#inspect) |
| [`oliveyoung-co-kr/review-stats`](../models/oliveyoung-co-kr/review-stats.md) | Ratings and review counts for a goods number without fetching review text. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oliveyoung-co-kr%2Freview-stats#inspect) |
| [`oliveyoung-co-kr/reviews`](../models/oliveyoung-co-kr/reviews.md) | Review text for a goods number from search or product. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oliveyoung-co-kr%2Freviews#inspect) |
| [`oliveyoung-co-kr/search`](../models/oliveyoung-co-kr/search.md) | Start here to find goods numbers for product, reviews and review_stats. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oliveyoung-co-kr%2Fsearch#inspect) |
| [`oliveyoung-co-kr/search-filters`](../models/oliveyoung-co-kr/search-filters.md) | To narrow a search by category or brand, or to see how hits distribute across categories and brands. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=oliveyoung-co-kr%2Fsearch-filters#inspect) |

## Quick start

[Preview `oliveyoung-co-kr/popular-keywords` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=oliveyoung-co-kr%2Fpopular-keywords) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oliveyoung-co-kr/popular-keywords"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
