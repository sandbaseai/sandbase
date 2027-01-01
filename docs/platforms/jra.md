# JRA API: 5 endpoints with pricing and code examples

Call 5 JRA endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`jra-go-jp/horse-history`](../models/jra-go-jp/horse-history.md) | For a JRA horse's form or career by its 10-digit horse_id (from race_card or results) or a jra.go.jp horse page URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jra-go-jp%2Fhorse-history#inspect) |
| [`jra-go-jp/odds`](../models/jra-go-jp/odds.md) | For a JRA race's win and place odds or implied probabilities (1/odds), live on race day or final afterwards. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jra-go-jp%2Fodds#inspect) |
| [`jra-go-jp/race-calendar`](../models/jra-go-jp/race-calendar.md) | To find which JRA races ran or run on a date or at a racecourse, and their race_ids for race_card, odds and results. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jra-go-jp%2Frace-calendar#inspect) |
| [`jra-go-jp/results`](../models/jra-go-jp/results.md) | For results, finishing order, cancellations or payouts of a JRA race, or the full field of a past race. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jra-go-jp%2Fresults#inspect) |
| [`jra-go-jp/track-condition`](../models/jra-go-jp/track-condition.md) | For the current going, cushion value or moisture of a JRA racecourse racing this week. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=jra-go-jp%2Ftrack-condition#inspect) |

## Quick start

[Preview `jra-go-jp/horse-history` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=jra-go-jp%2Fhorse-history) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "jra-go-jp/horse-history", "horse_id": "2012102013"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
