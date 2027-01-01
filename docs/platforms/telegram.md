# Telegram API: 11 endpoints with pricing and code examples

Call 11 Telegram endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 2 endpoints with a shared daily allowance](../browse/free-quota.md#quota-telegram) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`telegram/group`](../models/telegram/group.md) | Look up public group metadata, member counts, and configured administrator bots for a specified Telegram group. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=telegram%2Fgroup#inspect) |
| [`telegram/members`](../models/telegram/members.md) | List visible members of a public Telegram group using its username or link. | [$0.001–$0.05 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=telegram%2Fmembers#inspect) |
| [`telegram/search`](../models/telegram/search.md) | Search public Telegram channel messages matching a keyword query. Returns matching posts along with channel metadata, view counts, and… | [$0.001–$0.005 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=telegram%2Fsearch#inspect) |
| [`telegram/user-profile`](../models/telegram/user-profile.md) | Get public profile details for a Telegram personal account or bot using a username or profile link. | [$0.001 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=telegram%2Fuser-profile#inspect) |
| [`telegram/web/batch-channel-info`](../models/telegram/web/batch-channel-info.md) | Returns basic channel profile details including title, description, and verified status for multiple public Telegram channels at once. | [$0.008 per call](https://sandbaseai.github.io/cli/?model=telegram%2Fweb%2Fbatch-channel-info#inspect) |
| [`telegram/web/channel-info`](../models/telegram/web/channel-info.md) | Returns public metadata for a Telegram channel, including title, description, verified status, and username, using the public web preview. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=telegram%2Fweb%2Fchannel-info#inspect) |
| [`telegram/web/channel-posts`](../models/telegram/web/channel-posts.md) | Get a public Telegram channel's recent posts: text, media, forwards, replies, link previews, reactions, views and time, with cursor… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=telegram%2Fweb%2Fchannel-posts#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=telegram%2Fweb%2Fchannel-posts) |
| [`telegram/web/channel-search`](../models/telegram/web/channel-search.md) | Returns messages matching a search keyword from a specific Telegram channel. Filter results using channel username, query term, and result… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=telegram%2Fweb%2Fchannel-search#inspect) |
| [`telegram/web/post-comments`](../models/telegram/web/post-comments.md) | Returns comments from the linked discussion group of a specified Telegram channel post. Filters include the channel username, post ID, and… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=telegram%2Fweb%2Fpost-comments#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=telegram%2Fweb%2Fpost-comments) |
| [`telegram/web/post-detail`](../models/telegram/web/post-detail.md) | Retrieves details for a single public Telegram channel post parsed from the web embed view. Provide the channel username and post ID to… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=telegram%2Fweb%2Fpost-detail#inspect) |
| [`telegram/web/similar-channels`](../models/telegram/web/similar-channels.md) | Returns Telegram's official similar channel recommendations based on a specified channel username for channel discovery and audience… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=telegram%2Fweb%2Fsimilar-channels#inspect) |

## Quick start

[Preview `telegram/group` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=telegram%2Fgroup) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "telegram/group", "username": "DatascienceChats"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
