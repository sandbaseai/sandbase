# FantasyPros API: 6 endpoints with pricing and code examples

Call 6 FantasyPros endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`fantasypros/fantasy-point-lines`](../models/fantasypros/fantasy-point-lines.md) | Market-implied fantasy-point expectations to compare with the consensus projection for a player. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasypros%2Ffantasy-point-lines#inspect) |
| [`fantasypros/injury-report`](../models/fantasypros/injury-report.md) | Who is hurt before setting a lineup, or one team's or position's injury designations for a week. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasypros%2Finjury-report#inspect) |
| [`fantasypros/player`](../models/fantasypros/player.md) | When you have a player_id from rankings, projections, search_players or injury_report and want the full outlook, news and history for one… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasypros%2Fplayer#inspect) |
| [`fantasypros/projections`](../models/fantasypros/projections.md) | Weekly projected points and stat lines for a position, or season-long projections with week 0. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasypros%2Fprojections#inspect) |
| [`fantasypros/rankings`](../models/fantasypros/rankings.md) | Weekly start/sit rankings for a position (for example Week 3 PPR running backs), rest-of-season or draft consensus, or to find a player_id… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasypros%2Frankings#inspect) |
| [`fantasypros/search-players`](../models/fantasypros/search-players.md) | To resolve a player name to the player_id the player function needs, or to find the player's page URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=fantasypros%2Fsearch-players#inspect) |

## Quick start

[Preview `fantasypros/fantasy-point-lines` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=fantasypros%2Ffantasy-point-lines) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "fantasypros/fantasy-point-lines"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
