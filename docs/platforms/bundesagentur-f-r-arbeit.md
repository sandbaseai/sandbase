# Bundesagentur für Arbeit API: 3 endpoints with pricing and code examples

Call 3 Bundesagentur für Arbeit endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`arbeitsagentur-de/get-salary-stats`](../models/arbeitsagentur-de/get-salary-stats.md) | Get gross monthly salary percentiles, median earnings, and skill levels from German Entgeltatlas data using a 5-digit KldB occupation code. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=arbeitsagentur-de%2Fget-salary-stats#inspect) |
| [`arbeitsagentur-de/search-jobs`](../models/arbeitsagentur-de/search-jobs.md) | Finding active job postings in Germany and DACH listed on Bundesagentur für Arbeit Jobsuche. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=arbeitsagentur-de%2Fsearch-jobs#inspect) |
| [`arbeitsagentur-de/search-occupations`](../models/arbeitsagentur-de/search-occupations.md) | Looking up official German occupation names and BERUFENET IDs. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=arbeitsagentur-de%2Fsearch-occupations#inspect) |

## Quick start

[Preview `arbeitsagentur-de/get-salary-stats` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=arbeitsagentur-de%2Fget-salary-stats) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "arbeitsagentur-de/get-salary-stats", "kldb": "43102"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
