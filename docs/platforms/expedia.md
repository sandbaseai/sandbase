# Expedia API: 4 endpoints with pricing and code examples

Call 4 Expedia endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`expedia/car-rental`](../models/expedia/car-rental.md) | Search car rental quotes, vehicle categories, and vendor rates on Expedia using location keywords or car search URLs. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=expedia%2Fcar-rental#inspect) |
| [`expedia/profile`](../models/expedia/profile.md) | Retrieve comprehensive hotel information, star classifications, guest review scores, and physical location data from an Expedia or… | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=expedia%2Fprofile#inspect) |
| [`expedia/reviews`](../models/expedia/reviews.md) | List guest reviews, ratings, and stay details for a specific property using an Expedia or Hotels.com hotel URL. | [$0.002084–$0.02084 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=expedia%2Freviews#inspect) |
| [`expedia/search`](../models/expedia/search.md) | Search for hotels and accommodation listings on Expedia by destination keyword. Returns property details, nightly rates, total rates,… | [$0.002084–$0.018756 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=expedia%2Fsearch#inspect) |

## Quick start

[Preview `expedia/car-rental` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=expedia%2Fcar-rental) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "expedia/car-rental", "keyword": "Las Vegas, Nevada, United States of America"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
