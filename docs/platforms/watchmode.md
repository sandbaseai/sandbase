# Watchmode API: 5 endpoints with pricing and code examples

Call 5 Watchmode endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`watchmode/get-availability`](../models/watchmode/get-availability.md) | When the question is only 'where can I watch X (in country Y)'; lighter than get_title. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=watchmode%2Fget-availability#inspect) |
| [`watchmode/get-episodes`](../models/watchmode/get-episodes.md) | After get_title on a series, to list episodes and tell which are already out and on which service. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=watchmode%2Fget-episodes#inspect) |
| [`watchmode/get-title`](../models/watchmode/get-title.md) | After search_titles, to answer 'where can I stream it, who is in it, is it out yet' in one call. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=watchmode%2Fget-title#inspect) |
| [`watchmode/list-titles`](../models/watchmode/list-titles.md) | 'What's on Netflix right now', 'new series on Hulu', 'dramas on Apple TV in the UK'. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=watchmode%2Flist-titles#inspect) |
| [`watchmode/search-titles`](../models/watchmode/search-titles.md) | First step for 'where can I stream X': search the title, pick the combined_title_id, then call get_title or get_availability. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=watchmode%2Fsearch-titles#inspect) |

## Quick start

[Preview `watchmode/get-availability` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=watchmode%2Fget-availability) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "watchmode/get-availability", "combined_title_id": "03230017"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
