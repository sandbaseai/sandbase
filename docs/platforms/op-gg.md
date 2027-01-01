# OP.GG API: 7 endpoints with pricing and code examples

Call 7 OP.GG endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`op-gg/get-champion-analysis`](../models/op-gg/get-champion-analysis.md) | Build, matchup or 'how strong is X in lane Y' questions. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=op-gg%2Fget-champion-analysis#inspect) |
| [`op-gg/get-summoner-profile`](../models/op-gg/get-summoner-profile.md) | Identity and rank questions about one player; take `puuid` and `riot_id` from here. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=op-gg%2Fget-summoner-profile#inspect) |
| [`op-gg/list-champion-leaderboard`](../models/op-gg/list-champion-leaderboard.md) | Find high-elo players of a champion to study; take `riot_id` into get_summoner_profile or list_summoner_matches. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=op-gg%2Flist-champion-leaderboard#inspect) |
| [`op-gg/list-champion-tiers`](../models/op-gg/list-champion-tiers.md) | Meta questions: what is strong in a lane right now. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=op-gg%2Flist-champion-tiers#inspect) |
| [`op-gg/list-champions`](../models/op-gg/list-champions.md) | Map champion names, ids and keys before calling get_champion_analysis or list_champion_leaderboard. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=op-gg%2Flist-champions#inspect) |
| [`op-gg/list-summoner-matches`](../models/op-gg/list-summoner-matches.md) | Recent performance of one player; take `id` and `created_at` of a game into get_match_detail for all ten players. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=op-gg%2Flist-summoner-matches#inspect) |
| [`op-gg/search-summoners`](../models/op-gg/search-summoners.md) | Start here when you have a player name but not the exact `gameName#tagLine`; take `riot_id` and `region` into get_summoner_profile and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=op-gg%2Fsearch-summoners#inspect) |

## Quick start

[Preview `op-gg/get-champion-analysis` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=op-gg%2Fget-champion-analysis) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "op-gg/get-champion-analysis", "champion": "Ahri"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
