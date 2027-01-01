# ForeverDB API: 6 endpoints with pricing and code examples

Call 6 ForeverDB endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`foreverdb/bis`](../models/foreverdb/bis.md) | Answer what gear a WoW Forever character should wear or aim for at its level: pass class, spec, level and mode. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=foreverdb%2Fbis#inspect) |
| [`foreverdb/dungeon`](../models/foreverdb/dungeon.md) | Answer what drops in a WoW Forever dungeon or raid, how its bosses work, or where it is. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=foreverdb%2Fdungeon#inspect) |
| [`foreverdb/dungeons`](../models/foreverdb/dungeons.md) | Answer which dungeons or raids a WoW Forever character should run at its level, or what instances exist. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=foreverdb%2Fdungeons#inspect) |
| [`foreverdb/item`](../models/foreverdb/item.md) | Look up an item from a `bis` pick or alternative, or any game item id (ids are shared with Wowhead). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=foreverdb%2Fitem#inspect) |
| [`foreverdb/sim`](../models/foreverdb/sim.md) | Answer how much damage a WoW Forever DPS spec does, which stats are worth most for it, or what rotation and gear the sim assumes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=foreverdb%2Fsim#inspect) |
| [`foreverdb/talent-builds`](../models/foreverdb/talent-builds.md) | Answer what talents a WoW Forever character should take: pass class, and spec and level when known. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=foreverdb%2Ftalent-builds#inspect) |

## Quick start

[Preview `foreverdb/bis` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=foreverdb%2Fbis) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "foreverdb/bis", "class": "druid", "spec": "balance"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
