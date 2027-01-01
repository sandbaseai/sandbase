# Forever Codex API: 3 endpoints with pricing and code examples

Call 3 Forever Codex endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`forever-codex/dungeon`](../models/forever-codex/dungeon.md) | Read one instance found through `dungeons` (pass its `slug`, like `deadmines` or `the-hall-of-thanes`). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=forever-codex%2Fdungeon#inspect) |
| [`forever-codex/dungeons`](../models/forever-codex/dungeons.md) | Answer which dungeons a WoW Forever character should run at its level and what they drop for its class. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=forever-codex%2Fdungeons#inspect) |
| [`forever-codex/talents`](../models/forever-codex/talents.md) | Answer which talents a WoW Forever character can take or should consider at its level (one point per level from 10; row N needs 5*(N-1)… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=forever-codex%2Ftalents#inspect) |

## Quick start

[Preview `forever-codex/dungeon` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=forever-codex%2Fdungeon) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "forever-codex/dungeon", "slug": "deadmines"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
