# SeatGeek API: 7 endpoints with pricing and code examples

Call 7 SeatGeek endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`seatgeek/event`](../models/seatgeek/event.md) | Detail for an event id from search_events, suggest or a pasted seatgeek.com event URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=seatgeek%2Fevent#inspect) |
| [`seatgeek/performer`](../models/seatgeek/performer.md) | Detail for a performer id or slug from search_performers, search_events or suggest. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=seatgeek%2Fperformer#inspect) |
| [`seatgeek/search-events`](../models/seatgeek/search-events.md) | Discovery: find events for a team, artist, venue, place or date range, then pass an event id to event. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=seatgeek%2Fsearch-events#inspect) |
| [`seatgeek/search-performers`](../models/seatgeek/search-performers.md) | Resolve a team, artist or show name to a SeatGeek performer id/slug before listing its events. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=seatgeek%2Fsearch-performers#inspect) |
| [`seatgeek/search-venues`](../models/seatgeek/search-venues.md) | Find a venue id by name or list venues in a city before listing events at a venue. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=seatgeek%2Fsearch-venues#inspect) |
| [`seatgeek/suggest`](../models/seatgeek/suggest.md) | Quickly resolve a partial name to SeatGeek ids across events, performers and venues in one call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=seatgeek%2Fsuggest#inspect) |
| [`seatgeek/venue`](../models/seatgeek/venue.md) | Detail for a venue id from search_venues, search_events or suggest. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=seatgeek%2Fvenue#inspect) |

## Quick start

[Preview `seatgeek/event` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=seatgeek%2Fevent) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "seatgeek/event", "event_id": 18383561}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
