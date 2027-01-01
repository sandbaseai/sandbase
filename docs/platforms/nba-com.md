# NBA.com API: 7 endpoints with pricing and code examples

Call 7 NBA.com endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nba/get-game-box-score`](../models/nba/get-game-box-score.md) | When you have a game id (list_games, list_player_box_scores, get_player_game_log) or a pasted nba.com/game URL and need player-level box… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nba%2Fget-game-box-score#inspect) |
| [`nba/get-player`](../models/nba/get-player.md) | When you have a person id (search_players, box scores) or a pasted nba.com/player URL. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nba%2Fget-player#inspect) |
| [`nba/get-player-game-log`](../models/nba/get-player-game-log.md) | For one player's season log; chain the game ids into get_game_box_score. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nba%2Fget-player-game-log#inspect) |
| [`nba/get-standings`](../models/nba/get-standings.md) | For the standings table; past seasons work with the season parameter. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nba%2Fget-standings#inspect) |
| [`nba/list-games`](../models/nba/list-games.md) | Start here to find game ids for get_game_box_score; today's date gives live scores (cached up to 5 minutes upstream). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nba%2Flist-games#inspect) |
| [`nba/list-player-box-scores`](../models/nba/list-player-box-scores.md) | To scan every player's line across games on a date or range, or a team's players; use get_game_box_score for one game and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nba%2Flist-player-box-scores#inspect) |
| [`nba/search-players`](../models/nba/search-players.md) | To resolve a player name to a person id before get_player or get_player_game_log. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=nba%2Fsearch-players#inspect) |

## Quick start

[Preview `nba/get-game-box-score` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nba%2Fget-game-box-score) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nba/get-game-box-score", "game_id": "0022600144"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
