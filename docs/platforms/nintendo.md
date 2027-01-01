# Nintendo API: 3 endpoints with pricing and code examples

Call 3 Nintendo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`nintendo/get-game`](../models/nintendo/get-game.md) | Looking up a specific Nintendo Switch or Switch 2 title's release date, price, publisher, and store metadata. | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=nintendo%2Fget-game#inspect) |
| [`nintendo/list-releases`](../models/nintendo/list-releases.md) | Tracking upcoming Nintendo release schedules, pre-orders, or newly launched Switch / Switch 2 games. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nintendo%2Flist-releases#inspect) |
| [`nintendo/search-games`](../models/nintendo/search-games.md) | Finding Nintendo console games, checking sale prices, or filtering the eShop catalog by platform or genre. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=nintendo%2Fsearch-games#inspect) |

## Quick start

[Preview `nintendo/get-game` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=nintendo%2Fget-game) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "nintendo/get-game", "game": "the-legend-of-zelda-breath-of-the-wild-switch"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
