# TodayTix API: 5 endpoints with pricing and code examples

Call 5 TodayTix endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`todaytix/locations`](../models/todaytix/locations.md) | First hop of discovery: resolve a city name to a TodayTix location id, timezone and currency. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=todaytix%2Flocations#inspect) |
| [`todaytix/search-shows`](../models/todaytix/search-shows.md) | Find shows by city, keyword or date, then pass a show id to show or showtimes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=todaytix%2Fsearch-shows#inspect) |
| [`todaytix/show`](../models/todaytix/show.md) | Detail for a show id from search_shows, or for a pasted todaytix.com show URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=todaytix%2Fshow#inspect) |
| [`todaytix/showtimes`](../models/todaytix/showtimes.md) | Availability and prices per performance for a show id; filter by date window to keep pages small. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=todaytix%2Fshowtimes#inspect) |
| [`todaytix/venue`](../models/todaytix/venue.md) | Where a show plays: pass venue.slug from a show card, or a todaytix.com venue URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=todaytix%2Fvenue#inspect) |

## Quick start

[Preview `todaytix/locations` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=todaytix%2Flocations) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "todaytix/locations"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
