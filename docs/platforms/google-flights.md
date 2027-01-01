# Google Flights API: 4 endpoints with pricing and code examples

Call 4 Google Flights endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`google-flights/autocomplete`](../models/google-flights/autocomplete.md) | Get Google Flights airport and city suggestions for a partial place name, with IATA codes and location IDs. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-flights%2Fautocomplete#inspect) |
| [`google-flights/calendar`](../models/google-flights/calendar.md) | Get the lowest Google Flights fare for each departure date in a range between two airports, for one-way or round trips. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-flights%2Fcalendar#inspect) |
| [`google-flights/deals`](../models/google-flights/deals.md) | Find discounted Google Flights fares from a departure airport, with destination, price, discount, dates and airline. | [$0.01 per call](https://sandbaseai.github.io/cli/?model=google-flights%2Fdeals#inspect) |
| [`google-flights/search`](../models/google-flights/search.md) | Google Flights itineraries for a route and date: airlines, times, stops, durations, prices and price insights. | [$0.015 per call](https://sandbaseai.github.io/cli/?model=google-flights%2Fsearch#inspect) |

## Quick start

[Preview `google-flights/autocomplete` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=google-flights%2Fautocomplete) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "google-flights/autocomplete", "q": "austin"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
