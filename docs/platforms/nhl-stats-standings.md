# NHL Stats & Standings API: 4 endpoints with pricing and code examples

Call 4 NHL Stats & Standings endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nhl/get-player`](../models/nhl/get-player.md) | When looking up a specific NHL player's profile and career statistics. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nhl%2Fget-player#inspect) |
| [`nhl/get-scoreboard`](../models/nhl/get-scoreboard.md) | When checking NHL schedules, live scores, or final scores for a given date. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nhl%2Fget-scoreboard#inspect) |
| [`nhl/get-standings`](../models/nhl/get-standings.md) | When checking NHL team records, points, goal differential, and division/conference rankings. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nhl%2Fget-standings#inspect) |
| [`nhl/get-team-roster`](../models/nhl/get-team-roster.md) | Get NHL team rosters grouped by position using a team abbreviation and optional season. Returns player bio details, jersey numbers, and… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nhl%2Fget-team-roster#inspect) |

## Quick start

[Preview `nhl/get-player` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nhl%2Fget-player) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nhl/get-player", "player_id": 8478402}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
