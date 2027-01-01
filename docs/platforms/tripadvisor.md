# Tripadvisor API: 3 endpoints with pricing and code examples

Call 3 Tripadvisor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`tripadvisor/place`](../models/tripadvisor/place.md) | Get one Tripadvisor place with rating, ranking, contacts, amenities, and prices. | $0.00015 per call |
| [`tripadvisor/reviews`](../models/tripadvisor/reviews.md) | Public reviews of a Tripadvisor hotel, restaurant or attraction by place ID: rating, title, text, date and reviewer. | $0.00015 per call |
| [`tripadvisor/search`](../models/tripadvisor/search.md) | Search Tripadvisor hotels, restaurants, attractions and places by keyword. | $0.00015 per call |

## Quick start

[Preview `tripadvisor/place` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tripadvisor%2Fplace) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tripadvisor/place", "place_id": "<place_id>"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
