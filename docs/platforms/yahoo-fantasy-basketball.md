# Yahoo Fantasy Basketball API: 5 endpoints with pricing and code examples

Call 5 Yahoo Fantasy Basketball endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`basketball-fantasysports-yahoo/list-players`](../models/basketball-fantasysports-yahoo/list-players.md) | Browse or rank players by 9-category stats in a public league. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=basketball-fantasysports-yahoo%2Flist-players#inspect) |
| [`basketball-fantasysports-yahoo/player-news`](../models/basketball-fantasysports-yahoo/player-news.md) | Recent news about a player resolved by search_players (news_url / player_id). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=basketball-fantasysports-yahoo%2Fplayer-news#inspect) |
| [`basketball-fantasysports-yahoo/player-rankings`](../models/basketball-fantasysports-yahoo/player-rankings.md) | Compare players by Yahoo's pre-season and actual rank windows in a public league. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=basketball-fantasysports-yahoo%2Fplayer-rankings#inspect) |
| [`basketball-fantasysports-yahoo/public-team-roster`](../models/basketball-fantasysports-yahoo/public-team-roster.md) | Pull lineup slots, player injury statuses, and category stats for Yahoo Fantasy Basketball teams using a league ID, team ID, and date or… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=basketball-fantasysports-yahoo%2Fpublic-team-roster#inspect) |
| [`basketball-fantasysports-yahoo/search-players`](../models/basketball-fantasysports-yahoo/search-players.md) | Resolve a player name to Yahoo player ids/keys before list_players, public_team_roster or player_news. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=basketball-fantasysports-yahoo%2Fsearch-players#inspect) |

## Quick start

[Preview `basketball-fantasysports-yahoo/list-players` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=basketball-fantasysports-yahoo%2Flist-players) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "basketball-fantasysports-yahoo/list-players", "league_id": "10000"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
