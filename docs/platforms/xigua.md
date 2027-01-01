# Xigua API: 6 endpoints with pricing and code examples

Call 6 Xigua endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

[View 1 endpoint with a shared daily allowance](../browse/free-quota.md#quota-xigua) · [Check remaining calls](https://sandbaseai.github.io/cli/api-quota/)

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`xigua/app-v2/one-video`](../models/xigua/app-v2/one-video.md) | Returns lightweight single video data and associated related video information from Xigua for a specific post by its unique item ID. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=xigua%2Fapp-v2%2Fone-video#inspect) |
| [`xigua/app-v2/one-video-play-url`](../models/xigua/app-v2/one-video-play-url.md) | Returns the direct playback URL for a specific Xigua video using its unique item identifier. Developers supply the target video ID to… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=xigua%2Fapp-v2%2Fone-video-play-url#inspect) |
| [`xigua/app-v2/search-video`](../models/xigua/app-v2/search-video.md) | Search Xigua Video (ByteDance long-form video) by keyword: titles, creators, duration, publish time and comment counts, with sort and… | [$0.001 per call](https://sandbaseai.github.io/cli/?model=xigua%2Fapp-v2%2Fsearch-video#inspect) · [Free quota](https://sandbaseai.github.io/cli/api-quota/?model=xigua%2Fapp-v2%2Fsearch-video) |
| [`xigua/app-v2/user-info`](../models/xigua/app-v2/user-info.md) | Returns profile and personal information for a specified Xigua account. Queries details using the target user identifier. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=xigua%2Fapp-v2%2Fuser-info#inspect) |
| [`xigua/app-v2/user-post-list`](../models/xigua/app-v2/user-post-list.md) | Returns a list of posts from a specific Xigua user account. Supports paginated results using timestamp cursor tokens. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=xigua%2Fapp-v2%2Fuser-post-list#inspect) |
| [`xigua/app-v2/video-comment-list`](../models/xigua/app-v2/video-comment-list.md) | Returns comments for a specified Xigua video. Supports paginating through discussion threads using offset and result count parameters. | [$0.001 per call](https://sandbaseai.github.io/cli/?model=xigua%2Fapp-v2%2Fvideo-comment-list#inspect) |

## Quick start

[Preview `xigua/app-v2/one-video` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=xigua%2Fapp-v2%2Fone-video) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "xigua/app-v2/one-video", "item_id": "7354954305222377999"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
