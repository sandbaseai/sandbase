# Sleeper API: 9 endpoints with pricing and code examples

Call 9 Sleeper endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`sleeper/league`](../models/sleeper/league.md) | Learn a league's lineup slots and scoring before advising on it. | variable (reference: $0.01) |
| [`sleeper/league-rosters`](../models/sleeper/league-rosters.md) | Lineup advice, start/sit, waiver and drop decisions for a team in a Sleeper league. | variable (reference: $0.01) |
| [`sleeper/league-users`](../models/sleeper/league-users.md) | Map a manager's name to their roster. | variable (reference: $0.01) |
| [`sleeper/matchups`](../models/sleeper/matchups.md) | Scores, opponents and start/sit checks on a week's starting lineups. | variable (reference: $0.01) |
| [`sleeper/nfl-schedule`](../models/sleeper/nfl-schedule.md) | Bye weeks, and whether a team's game has started. | variable (reference: $0.01) |
| [`sleeper/nfl-state`](../models/sleeper/nfl-state.md) | Find the current week before asking for matchups, transactions or lineup advice. | variable (reference: $0.01) |
| [`sleeper/players`](../models/sleeper/players.md) | Check specific players before recommending them. | variable (reference: $0.01) |
| [`sleeper/transactions`](../models/sleeper/transactions.md) | See who was picked up or dropped, or which waiver claims failed. | variable (reference: $0.01) |
| [`sleeper/trending-players`](../models/sleeper/trending-players.md) | Waiver-wire ideas; check the flags before suggesting a pickup. | variable (reference: $0.01) |

## Quick start

[Preview `sleeper/league` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=sleeper%2Fleague) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "sleeper/league", "league_id": "1383225688680583168"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
