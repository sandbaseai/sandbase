# Zockify API: 4 endpoints with pricing and code examples

Call 4 Zockify endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`zockify/class-guide`](../models/zockify/class-guide.md) | Answer what changed for a class in WoW Forever, which talents are new or gone, or whether Zockify has published builds for it yet. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zockify%2Fclass-guide#inspect) |
| [`zockify/gear-items`](../models/zockify/gear-items.md) | Answer which items are best for a WoW Forever character's slot at its level (for example `level 20 warrior head`), or list upgrade options. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zockify%2Fgear-items#inspect) |
| [`zockify/stat-weights`](../models/zockify/stat-weights.md) | Answer which stats matter most for a WoW Forever class or role (stat priority), or pick a `preset` id for `gear_items`. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zockify%2Fstat-weights#inspect) |
| [`zockify/talents`](../models/zockify/talents.md) | Answer what talents a WoW Forever class has, what a talent does at each rank, or plan a build (one point per level from 10, every 5 points… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=zockify%2Ftalents#inspect) |

## Quick start

[Preview `zockify/class-guide` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=zockify%2Fclass-guide) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "zockify/class-guide", "class": "druid"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
