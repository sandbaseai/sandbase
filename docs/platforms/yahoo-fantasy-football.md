# Yahoo Fantasy Football API: 5 endpoints with pricing and code examples

Call 5 Yahoo Fantasy Football endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`football-fantasysports-yahoo/list-players`](../models/football-fantasysports-yahoo/list-players.md) | Browse or rank players by projected or actual fantasy points in a public league. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=football-fantasysports-yahoo%2Flist-players#inspect) |
| [`football-fantasysports-yahoo/player-news`](../models/football-fantasysports-yahoo/player-news.md) | Recent news about a player resolved by search_players (news_url / player_id). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=football-fantasysports-yahoo%2Fplayer-news#inspect) |
| [`football-fantasysports-yahoo/player-rankings`](../models/football-fantasysports-yahoo/player-rankings.md) | Compare players by Yahoo's projected vs actual rank windows in a public league. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=football-fantasysports-yahoo%2Fplayer-rankings#inspect) |
| [`football-fantasysports-yahoo/public-team-roster`](../models/football-fantasysports-yahoo/public-team-roster.md) | Pull weekly team rosters, player lineup positions, and fantasy points from public Yahoo leagues using a team URL or league ID, team ID,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=football-fantasysports-yahoo%2Fpublic-team-roster#inspect) |
| [`football-fantasysports-yahoo/search-players`](../models/football-fantasysports-yahoo/search-players.md) | Resolve a player name to Yahoo player ids/keys before list_players, public_team_roster or player_news. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=football-fantasysports-yahoo%2Fsearch-players#inspect) |

## Quick start

[Preview `football-fantasysports-yahoo/list-players` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=football-fantasysports-yahoo%2Flist-players) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "football-fantasysports-yahoo/list-players", "league_id": "2820", "position": "RB", "stat_period": "S_S_2026", "status": "ALL"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
