# Resident Advisor API: 6 endpoints with pricing and code examples

Call 6 Resident Advisor endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`resident-advisor/areas`](../models/resident-advisor/areas.md) | First step of event discovery: you need the numeric `area_id` for `events`, or the time zone and currency of a city. | about $0.01 per call |
| [`resident-advisor/artist`](../models/resident-advisor/artist.md) | You have an artist id (from `search` or an event's `artists[].id`), an RA slug, or a pasted `https://ra.co/dj/{slug}` URL and need the… | about $0.01 per call |
| [`resident-advisor/event`](../models/resident-advisor/event.md) | You have an RA event id (from `events`, `search`, `venue`, `artist`) or a pasted `https://ra.co/events/{id}` URL and need details or… | about $0.01 per call |
| [`resident-advisor/events`](../models/resident-advisor/events.md) | Discover events by city and date; take `area_id` from `areas` and chain each `events[].id` into `event` for tickets. | about $0.01 per call |
| [`resident-advisor/search`](../models/resident-advisor/search.md) | You know a name (artist, club, party, promoter, city) and need its RA id to chain into `event`, `venue`, `artist` or `events`. | about $0.01 per call |
| [`resident-advisor/venue`](../models/resident-advisor/venue.md) | You have a venue id (from `search`, `events[].venue.id`, or a pasted `https://ra.co/clubs/{id}` URL) and need the venue's details or its… | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "resident-advisor/areas"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
