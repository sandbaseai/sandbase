# VK API: 4 endpoints with pricing and code examples

Call 4 VK endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`vk/community-info`](../models/vk/community-info.md) | Look up public profile data for a VK community using its numeric identifier or standard URL. | [$0.001791 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vk%2Fcommunity-info#inspect) |
| [`vk/community-posts`](../models/vk/community-posts.md) | List the latest posts from a public VK community wall using its numeric identifier or link. Returns up to 10 recent entries with text,… | [$0.018 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=vk%2Fcommunity-posts#inspect) |
| [`vk/user-posts`](../models/vk/user-posts.md) | Retrieve wall posts from a specific VK profile or community by handle, numeric ID, or page URL. Returns post content, attached media URLs,… | [$0.007645–$0.038225 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vk%2Fuser-posts#inspect) |
| [`vk/video-search`](../models/vk/video-search.md) | Search for videos on VK using text queries and retrieve video metadata, metrics, and owner details. | [$0.024–$0.12 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=vk%2Fvideo-search#inspect) |

## Quick start

[Preview `vk/community-info` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=vk%2Fcommunity-info) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "vk/community-info", "community_id": "22822305"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
