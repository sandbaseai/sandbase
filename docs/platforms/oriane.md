# Oriane API: 10 endpoints with pricing and code examples

Call 10 Oriane endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`oriane/instagram-posts-search`](../models/oriane/instagram-posts-search.md) | Search Oriane's indexed Instagram posts, captions and engagement. | [variable (reference: $0.42)](https://sandbaseai.github.io/cli/?model=oriane%2Finstagram-posts-search#inspect) |
| [`oriane/instagram-profile-lookup`](../models/oriane/instagram-profile-lookup.md) | Pass a canonical Instagram profile URL to look up account details in Oriane's index. | [variable (reference: $0.084)](https://sandbaseai.github.io/cli/?model=oriane%2Finstagram-profile-lookup#inspect) |
| [`oriane/instagram-profiles-search`](../models/oriane/instagram-profiles-search.md) | Search Oriane's indexed Instagram profiles, bios and follower counts. | [variable (reference: $0.42)](https://sandbaseai.github.io/cli/?model=oriane%2Finstagram-profiles-search#inspect) |
| [`oriane/tiktok-posts-search`](../models/oriane/tiktok-posts-search.md) | Search Oriane's indexed TikTok posts, captions and engagement. | [variable (reference: $0.42)](https://sandbaseai.github.io/cli/?model=oriane%2Ftiktok-posts-search#inspect) |
| [`oriane/tiktok-profile-lookup`](../models/oriane/tiktok-profile-lookup.md) | Pass a canonical TikTok profile URL to look up account details in Oriane's index. | [variable (reference: $0.084)](https://sandbaseai.github.io/cli/?model=oriane%2Ftiktok-profile-lookup#inspect) |
| [`oriane/tiktok-profiles-search`](../models/oriane/tiktok-profiles-search.md) | Search Oriane's indexed TikTok profiles, bios and follower counts. | [variable (reference: $0.42)](https://sandbaseai.github.io/cli/?model=oriane%2Ftiktok-profiles-search#inspect) |
| [`oriane/youtube-posts-search`](../models/oriane/youtube-posts-search.md) | Search Oriane's indexed YouTube posts, captions and engagement. | [variable (reference: $0.42)](https://sandbaseai.github.io/cli/?model=oriane%2Fyoutube-posts-search#inspect) |
| [`oriane/youtube-profile-lookup`](../models/oriane/youtube-profile-lookup.md) | Pass a canonical YouTube profile URL to look up account details in Oriane's index. | [variable (reference: $0.084)](https://sandbaseai.github.io/cli/?model=oriane%2Fyoutube-profile-lookup#inspect) |
| [`oriane/youtube-profiles-search`](../models/oriane/youtube-profiles-search.md) | Search Oriane's indexed YouTube profiles, bios and follower counts. | [variable (reference: $0.42)](https://sandbaseai.github.io/cli/?model=oriane%2Fyoutube-profiles-search#inspect) |
| [`oriane/youtube-video-lookup`](../models/oriane/youtube-video-lookup.md) | Resolve a canonical YouTube post/video URL against Oriane's index. | [variable (reference: $0.084)](https://sandbaseai.github.io/cli/?model=oriane%2Fyoutube-video-lookup#inspect) |

## Quick start

[Preview `oriane/instagram-posts-search` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=oriane%2Finstagram-posts-search) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/instagram-posts-search", "handle": "nasa"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
