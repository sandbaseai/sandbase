# SpotHero parking API: 11 endpoints with pricing and code examples

Call 11 SpotHero parking endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`spothero/airports`](../models/spothero/airports.md) | Look up an airport's IATA code or destination id before search_airport_parking or destination. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fairports#inspect) |
| [`spothero/cities`](../models/spothero/cities.md) | Check whether SpotHero covers a city and get a starting coordinate for search_parking or search_monthly_parking. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fcities#inspect) |
| [`spothero/destination`](../models/spothero/destination.md) | Resolve a destination id to coordinates before search_parking, or show a venue's typical price ranges. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fdestination#inspect) |
| [`spothero/destination-events`](../models/spothero/destination-events.md) | Find event dates and SpotHero's event parking windows at a venue before pricing with search_parking. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fdestination-events#inspect) |
| [`spothero/facility-quote`](../models/spothero/facility-quote.md) | Re-price a facility found by a search for a different window, or read its full details. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Ffacility-quote#inspect) |
| [`spothero/facility-reviews`](../models/spothero/facility-reviews.md) | Read what customers say about a facility found by a search. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Ffacility-reviews#inspect) |
| [`spothero/search-airport-parking`](../models/spothero/search-airport-parking.md) | Compare off-airport and on-airport parking prices for a trip; airports and their codes come from `airports`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fsearch-airport-parking#inspect) |
| [`spothero/search-destinations`](../models/spothero/search-destinations.md) | Turn a venue name into a SpotHero destination_id and coordinates, then follow it into destination_events (that venue's event parking… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fsearch-destinations#inspect) |
| [`spothero/search-events`](../models/spothero/search-events.md) | Turn a team, artist or event title into destination coordinates and an event parking window for search_parking. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fsearch-events#inspect) |
| [`spothero/search-monthly-parking`](../models/spothero/search-monthly-parking.md) | Find commuter or resident monthly parking near an address; coordinates come from `cities`, `destination` or `airports`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fsearch-monthly-parking#inspect) |
| [`spothero/search-parking`](../models/spothero/search-parking.md) | Find parking near a place or venue for a specific arrival and departure time and compare quoted prices; follow `facility_id` into… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=spothero%2Fsearch-parking#inspect) |

## Quick start

[Preview `spothero/airports` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=spothero%2Fairports) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "spothero/airports"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
