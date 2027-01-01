# Bangumi API: 3 endpoints with pricing and code examples

Call 3 Bangumi endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`bangumi/calendar`](../models/bangumi/calendar.md) | List the current season's anime broadcasting schedule across weekdays from Bangumi with an optional count limit. | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=bangumi%2Fcalendar#inspect) |
| [`bangumi/search-subjects`](../models/bangumi/search-subjects.md) | Search Bangumi subjects across anime, books, games, music, and live-action media using text keywords. Returns matched titles, ratings,… | [$0.045 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=bangumi%2Fsearch-subjects#inspect) |
| [`bangumi/subject-detail`](../models/bangumi/subject-detail.md) | Look up comprehensive metadata for a Bangumi entry using a subject link or ID. Returns titles, categories, community scores, user tracking… | [$0.025001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=bangumi%2Fsubject-detail#inspect) |

## Quick start

[Preview `bangumi/calendar` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=bangumi%2Fcalendar) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "bangumi/calendar"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
