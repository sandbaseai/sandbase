# Agoda API: 6 endpoints with pricing and code examples

Call 6 Agoda endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`agoda/property-faq`](../models/agoda/property-faq.md) | Quick facts and policy Q&A for a known property id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=agoda%2Fproperty-faq#inspect) |
| [`agoda/property-reviews`](../models/agoda/property-reviews.md) | Review text and score breakdown for a known property id; Agoda-only counts with provider_id 332. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=agoda%2Fproperty-reviews#inspect) |
| [`agoda/property-rooms`](../models/agoda/property-rooms.md) | Exact-date, room-type-level, tax-inclusive totals with cancellation terms for a known property id. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=agoda%2Fproperty-rooms#inspect) |
| [`agoda/search`](../models/agoda/search.md) | Compare properties for exact dates and guests; get property ids for the detail functions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=agoda%2Fsearch#inspect) |
| [`agoda/suggest`](../models/agoda/suggest.md) | Start here to turn a place or property name into Agoda ids. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=agoda%2Fsuggest#inspect) |
| [`agoda/top-destinations`](../models/agoda/top-destinations.md) | Discover city ids to search without a free-text query. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=agoda%2Ftop-destinations#inspect) |

## Quick start

[Preview `agoda/property-faq` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=agoda%2Fproperty-faq) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/property-faq", "property_id": 10}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
