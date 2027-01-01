# Are.na API: 7 endpoints with pricing and code examples

Call 7 Are.na endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`are-na/block`](../models/are-na/block.md) | You have a block id from search or channel_contents and want the full record (all image sizes, text in markdown/html/plain). | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=are-na%2Fblock#inspect) |
| [`are-na/block-connections`](../models/are-na/block-connections.md) | Follow a reference sideways: from one good block to the other channels that collected it. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=are-na%2Fblock-connections#inspect) |
| [`are-na/channel`](../models/are-na/channel.md) | You have a channel id/slug from search, channel_contents, block_connections or user_channels and want its metadata; use channel_contents… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=are-na%2Fchannel#inspect) |
| [`are-na/channel-contents`](../models/are-na/channel-contents.md) | After channel or search: list what a channel contains. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=are-na%2Fchannel-contents#inspect) |
| [`are-na/search`](../models/are-na/search.md) | Start here to find channels and blocks on a topic; chain the returned ids/slugs into channel, channel_contents, block, block_connections,… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=are-na%2Fsearch#inspect) |
| [`are-na/user`](../models/are-na/user.md) | You have a user id/slug (channel owner, block author, search result) and want the profile; use user_channels for their channels. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=are-na%2Fuser#inspect) |
| [`are-na/user-channels`](../models/are-na/user-channels.md) | After user or a search hit on a person: list their channels, then channel_contents for each. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=are-na%2Fuser-channels#inspect) |

## Quick start

[Preview `are-na/block` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=are-na%2Fblock) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "are-na/block", "id": "48086818"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
