# Agoda API: 6 endpoints with pricing and code examples

Call 6 Agoda endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`agoda/property-faq`](../models/agoda/property-faq.md) | Quick facts and policy Q&A for a known property id. | about $0.01 per call |
| [`agoda/property-reviews`](../models/agoda/property-reviews.md) | Review text and score breakdown for a known property id; Agoda-only counts with provider_id 332. | about $0.01 per call |
| [`agoda/property-rooms`](../models/agoda/property-rooms.md) | Exact-date, room-type-level, tax-inclusive totals with cancellation terms for a known property id. | about $0.01 per call |
| [`agoda/search`](../models/agoda/search.md) | Compare properties for exact dates and guests; get property ids for the detail functions. | about $0.01 per call |
| [`agoda/suggest`](../models/agoda/suggest.md) | Start here to turn a place or property name into Agoda ids. | about $0.01 per call |
| [`agoda/top-destinations`](../models/agoda/top-destinations.md) | Discover city ids to search without a free-text query. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "agoda/property-faq", "property_id": 10}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
