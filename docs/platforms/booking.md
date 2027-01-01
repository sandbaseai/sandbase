# Booking API: 3 endpoints with pricing and code examples

Call 3 Booking endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`booking/prices`](../models/booking/prices.md) | Get room rates, availability, and stay conditions for a specific Booking property across a window of calendar dates. | $0.002084 per run in this example (actual price may vary) |
| [`booking/profile`](../models/booking/profile.md) | Look up profile information, facilities, guest ratings, and location data for a single accommodation using its property URL. | $0.002084 per run in this example (actual price may vary) |
| [`booking/reviews`](../models/booking/reviews.md) | List guest reviews, scores, and stay details for a specific Booking.com property using its hotel page URL. | $0.002084–$0.01042 per run in these examples (actual price may fall outside this range) |

## Quick start

[Preview `booking/prices` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=booking%2Fprices) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "booking/prices", "url": "https://www.booking.com/hotel/jp/park-hyatt-tokyo.html"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
