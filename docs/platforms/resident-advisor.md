# Resident Advisor API: 6 endpoints with pricing and code examples

Call 6 Resident Advisor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`resident-advisor/areas`](../models/resident-advisor/areas.md) | First step of event discovery: you need the numeric `area_id` for `events`, or the time zone and currency of a city. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=resident-advisor%2Fareas#inspect) |
| [`resident-advisor/artist`](../models/resident-advisor/artist.md) | You have an artist id (from `search` or an event's `artists[].id`), an RA slug, or a pasted `https://ra.co/dj/{slug}` URL and need the… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=resident-advisor%2Fartist#inspect) |
| [`resident-advisor/event`](../models/resident-advisor/event.md) | You have an RA event id (from `events`, `search`, `venue`, `artist`) or a pasted `https://ra.co/events/{id}` URL and need details or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=resident-advisor%2Fevent#inspect) |
| [`resident-advisor/events`](../models/resident-advisor/events.md) | Discover events by city and date; take `area_id` from `areas` and chain each `events[].id` into `event` for tickets. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=resident-advisor%2Fevents#inspect) |
| [`resident-advisor/search`](../models/resident-advisor/search.md) | You know a name (artist, club, party, promoter, city) and need its RA id to chain into `event`, `venue`, `artist` or `events`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=resident-advisor%2Fsearch#inspect) |
| [`resident-advisor/venue`](../models/resident-advisor/venue.md) | You have a venue id (from `search`, `events[].venue.id`, or a pasted `https://ra.co/clubs/{id}` URL) and need the venue's details or its… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=resident-advisor%2Fvenue#inspect) |

## Quick start

[Preview `resident-advisor/areas` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=resident-advisor%2Fareas) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/areas", "query": "berlin"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
