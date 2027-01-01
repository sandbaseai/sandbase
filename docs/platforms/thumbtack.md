# Thumbtack API: 3 endpoints with pricing and code examples

Call 3 Thumbtack endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`thumbtack/profile`](../models/thumbtack/profile.md) | Retrieve comprehensive professional profiles from Thumbtack using a service ID, category ID, and ZIP code. Returns business overviews,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=thumbtack%2Fprofile#inspect) |
| [`thumbtack/reviews`](../models/thumbtack/reviews.md) | List customer reviews for a specific professional service on Thumbtack using its service ID. Filter and sort feedback by ratings,… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=thumbtack%2Freviews#inspect) |
| [`thumbtack/search`](../models/thumbtack/search.md) | Search for local service professionals and businesses on Thumbtack by service keyword and ZIP Code. Returns matching vendor listings with… | [$0.01 per call](https://sandbaseai.github.io/cli/?model=thumbtack%2Fsearch#inspect) |

## Quick start

[Preview `thumbtack/profile` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=thumbtack%2Fprofile) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "thumbtack/profile", "service_id": "599277696333332487", "category_id": "219264413294461288", "zip_code": "10001"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
