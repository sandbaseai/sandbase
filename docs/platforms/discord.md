# Discord API: 6 endpoints with pricing and code examples

Call 6 Discord endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`discord/directory`](../models/discord/directory.md) | List discoverable public Discord servers filtered by category presets. Accepts an optional category filter, result limit, and pagination… | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=discord%2Fdirectory#inspect) |
| [`discord/search`](../models/discord/search.md) | Search public Discord servers by keyword to retrieve server details, member counts, online activity levels, and directory links. | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=discord%2Fsearch#inspect) |
| [`discord/search-users`](../models/discord/search-users.md) | Search for public Discord accounts matching a query by username or display name. Returns matching user profiles, identifiers, avatars, and… | [$0.002084–$0.01042 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=discord%2Fsearch-users#inspect) |
| [`discord/server`](../models/discord/server.md) | Retrieve public server metadata, member counts, and invite channel information using a Discord invite link or code. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=discord%2Fserver#inspect) |
| [`discord/server-info`](../models/discord/server-info.md) | Look up public Discord server metadata and active member counts using an invite code, invite URL, or server ID. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=discord%2Fserver-info#inspect) |
| [`discord/server-widget`](../models/discord/server-widget.md) | Get public widget metadata for a Discord server using its numeric server ID. | [$0.004791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=discord%2Fserver-widget#inspect) |

## Quick start

[Preview `discord/directory` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=discord%2Fdirectory) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "discord/directory"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
