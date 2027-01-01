# Airbnb API: 5 endpoints with pricing and code examples

Call 5 Airbnb endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`airbnb/calendar`](../models/airbnb/calendar.md) | Get daily booking availability and stay restrictions for an Airbnb listing using its URL or property ID. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=airbnb%2Fcalendar#inspect) |
| [`airbnb/host`](../models/airbnb/host.md) | Look up public host profile details, ratings, and listing references using an Airbnb host ID or user profile URL. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=airbnb%2Fhost#inspect) |
| [`airbnb/property-detail`](../models/airbnb/property-detail.md) | Look up detailed listing information for an Airbnb property using its room URL or listing ID. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=airbnb%2Fproperty-detail#inspect) |
| [`airbnb/reviews`](../models/airbnb/reviews.md) | List guest reviews, ratings, reviewer names, and timestamps for an Airbnb listing URL or property ID. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=airbnb%2Freviews#inspect) |
| [`airbnb/search`](../models/airbnb/search.md) | Search Airbnb stays by location and dates, with listing name, price, rating, reviews, room type, photos and coordinates. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=airbnb%2Fsearch#inspect) |

## Quick start

[Preview `airbnb/calendar` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=airbnb%2Fcalendar) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "airbnb/calendar", "url": "https://www.airbnb.com/rooms/12937"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
