# Roblox API: 9 endpoints with pricing and code examples

Call 9 Roblox endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`roblox/badges`](../models/roblox/badges.md) | Which badges a Roblox game awards and how many players earned each, as a proxy for player progress and engagement. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fbadges#inspect) |
| [`roblox/charts`](../models/roblox/charts.md) | Which Roblox games are the most played, trending, top earning or top rated right now, with live player counts, overall or for one country… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fcharts#inspect) |
| [`roblox/creator`](../models/roblox/creator.md) | Who is behind a Roblox game or studio: a creator's or group's profile, member count, and the list of experiences they published with live… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fcreator#inspect) |
| [`roblox/creator-search`](../models/roblox/creator-search.md) | Find a Roblox creator, player or studio group by name to get its id for the creator function. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fcreator-search#inspect) |
| [`roblox/experience`](../models/roblox/experience.md) | Stats and details for a specific Roblox game: how many are playing now, total visits, favorites, rating, who made it, when it was last… | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fexperience#inspect) |
| [`roblox/game-passes`](../models/roblox/game-passes.md) | What a Roblox game sells and for how many Robux: VIP passes, perks and their prices. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fgame-passes#inspect) |
| [`roblox/marketplace-item`](../models/roblox/marketplace-item.md) | Price and details of a specific Roblox avatar item or bundle, including what a limited item resells for. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fmarketplace-item#inspect) |
| [`roblox/marketplace-search`](../models/roblox/marketplace-search.md) | Find Roblox avatar items or bundles and their Robux prices, popularity and limited status. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fmarketplace-search#inspect) |
| [`roblox/search`](../models/roblox/search.md) | Find Roblox games about a topic or by name (tower defense, obby, Adopt Me) and see how many are playing each. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=roblox%2Fsearch#inspect) |

## Quick start

[Preview `roblox/badges` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=roblox%2Fbadges) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "roblox/badges", "place_id": 920587237}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
