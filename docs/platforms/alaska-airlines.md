# Alaska Airlines API: 8 endpoints with pricing and code examples

Call 8 Alaska Airlines endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`alaskaair/airport-guide`](../models/alaskaair/airport-guide.md) | You have an IATA code from `airports`, `schedule` or `fare_search` and want the on-the-ground details Alaska posts for it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alaskaair%2Fairport-guide#inspect) |
| [`alaskaair/airport-suggest`](../models/alaskaair/airport-suggest.md) | Resolve a city or partial name to IATA codes before `schedule` or `fare_search`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alaskaair%2Fairport-suggest#inspect) |
| [`alaskaair/airports`](../models/alaskaair/airports.md) | Enumerate or filter stations by country, name prefix or Alaska-operated only. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alaskaair%2Fairports#inspect) |
| [`alaskaair/fare-calendar`](../models/alaskaair/fare-calendar.md) | Find the cheapest days to fly a city pair before running `fare_search` for one date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alaskaair%2Ffare-calendar#inspect) |
| [`alaskaair/fare-search`](../models/alaskaair/fare-search.md) | Compare prices or points for a city pair and date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alaskaair%2Ffare-search#inspect) |
| [`alaskaair/flight-status`](../models/alaskaair/flight-status.md) | You know a flight number (`1`, `AS 505`) and a date. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alaskaair%2Fflight-status#inspect) |
| [`alaskaair/flight-statuses`](../models/alaskaair/flight-statuses.md) | Poll many flights cheaply (a few hundred bytes per flight) or enrich `schedule` rows. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alaskaair%2Fflight-statuses#inspect) |
| [`alaskaair/schedule`](../models/alaskaair/schedule.md) | Find which flights operate between two airports on a date (no prices). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=alaskaair%2Fschedule#inspect) |

## Quick start

[Preview `alaskaair/airport-guide` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=alaskaair%2Fairport-guide) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "alaskaair/airport-guide", "code": "SEA"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
