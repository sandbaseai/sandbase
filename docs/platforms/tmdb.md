# TMDB API: 7 endpoints with pricing and code examples

Call 7 TMDB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`tmdb/get-credits`](../models/tmdb/get-credits.md) | Who is in a film or show and who made it, beyond the top-billed strip get_title returns. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tmdb%2Fget-credits#inspect) |
| [`tmdb/get-person`](../models/tmdb/get-person.md) | Who someone is and what they have been in or worked on. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tmdb%2Fget-person#inspect) |
| [`tmdb/get-release-dates`](../models/tmdb/get-release-dates.md) | Is a film out yet, where and when it was or will be released, and with which rating. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tmdb%2Fget-release-dates#inspect) |
| [`tmdb/get-season`](../models/tmdb/get-season.md) | Episode list and air dates of a season; is a new episode out yet. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tmdb%2Fget-season#inspect) |
| [`tmdb/get-title`](../models/tmdb/get-title.md) | Details of a known movie or show: when it came out, what it is about, who is in it, how it is rated, and whether TMDB shows it as streaming. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tmdb%2Fget-title#inspect) |
| [`tmdb/get-watch-providers`](../models/tmdb/get-watch-providers.md) | Streaming availability: where to stream, rent or buy a title in a given country (ISO 3166-1 alpha-2, default US). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tmdb%2Fget-watch-providers#inspect) |
| [`tmdb/search`](../models/tmdb/search.md) | Resolve a title or person name to a TMDB id and media type before calling get_title, get_credits, get_watch_providers, get_release_dates,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=tmdb%2Fsearch#inspect) |

## Quick start

[Preview `tmdb/get-credits` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=tmdb%2Fget-credits) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tmdb/get-credits", "media_type": "movie", "tmdb_id": 27205}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
