# Talents Forever API: 3 endpoints with pricing and code examples

Call 3 Talents Forever endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`talentsforever/builds`](../models/talentsforever/builds.md) | Answer which talent build a WoW Forever class or spec should take at 60 or at the level 30 cap. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=talentsforever%2Fbuilds#inspect) |
| [`talentsforever/leveling`](../models/talentsforever/leveling.md) | Answer which talents a leveling WoW Forever character should have at its level ("level 20 Arms warrior"): pass class, spec and level and… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=talentsforever%2Fleveling#inspect) |
| [`talentsforever/talents`](../models/talentsforever/talents.md) | Answer what a WoW Forever talent does, what a class's trees hold, or exactly which talents a shared build link takes. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=talentsforever%2Ftalents#inspect) |

## Quick start

[Preview `talentsforever/builds` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=talentsforever%2Fbuilds) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "talentsforever/builds", "class": "druid"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
