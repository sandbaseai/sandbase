# World Table Tennis API: 5 endpoints with pricing and code examples

Call 5 World Table Tennis endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`worldtabletennis/event-results`](../models/worldtabletennis/event-results.md) | Official match results for one WTT/ITTF event, identified by its numeric event id (from `events`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=worldtabletennis%2Fevent-results#inspect) |
| [`worldtabletennis/events`](../models/worldtabletennis/events.md) | Search the WTT/ITTF tournament calendar (2022 to date, including scheduled events). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=worldtabletennis%2Fevents#inspect) |
| [`worldtabletennis/match`](../models/worldtabletennis/match.md) | One match card by event id and WTT document code (as listed by `event_results`): competitors with ITTF ids and associations, best-of,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=worldtabletennis%2Fmatch#inspect) |
| [`worldtabletennis/ranking-weeks`](../models/worldtabletennis/ranking-weeks.md) | Published ITTF senior ranking weeks (year, week number, publication date), newest first. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=worldtabletennis%2Franking-weeks#inspect) |
| [`worldtabletennis/rankings`](../models/worldtabletennis/rankings.md) | Current ITTF world ranking list. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=worldtabletennis%2Frankings#inspect) |

## Quick start

[Preview `worldtabletennis/event-results` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=worldtabletennis%2Fevent-results) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "worldtabletennis/event-results", "event_id": 3246}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
