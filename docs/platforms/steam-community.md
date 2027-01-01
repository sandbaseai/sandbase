# Steam Community API: 4 endpoints with pricing and code examples

Call 4 Steam Community endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`steamcommunity/get-discussion`](../models/steamcommunity/get-discussion.md) | Pass a pasted topic link steamcommunity.com/app/<app_id>/discussions/<forum>/<topic_id>/ as url, or app_id, forum and topic_id from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steamcommunity%2Fget-discussion#inspect) |
| [`steamcommunity/get-item`](../models/steamcommunity/get-item.md) | Use with a published file id from search_items or a pasted steamcommunity.com/sharedfiles/filedetails/?id=<id> link. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steamcommunity%2Fget-item#inspect) |
| [`steamcommunity/list-discussions`](../models/steamcommunity/list-discussions.md) | Needs the game's Steam app_id (store-steampowered-com search_games resolves a name) and the subforum number from… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steamcommunity%2Flist-discussions#inspect) |
| [`steamcommunity/search-items`](../models/steamcommunity/search-items.md) | Search public Steam Workshop items by game app ID and text query. Retrieve file metadata, user engagement counts, star ratings, and direct… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=steamcommunity%2Fsearch-items#inspect) |

## Quick start

[Preview `steamcommunity/get-discussion` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=steamcommunity%2Fget-discussion) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "steamcommunity/get-discussion", "url": "https://steamcommunity.com/app/10/discussions/0/415058161127970260/"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
