# Oriane API: 10 endpoints with pricing and code examples

Call 10 Oriane endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`oriane/instagram-posts-search`](../models/oriane/instagram-posts-search.md) | Search Oriane's indexed Instagram posts, captions and engagement. | from $0.42 per run, depending on parameters |
| [`oriane/instagram-profile-lookup`](../models/oriane/instagram-profile-lookup.md) | Pass a canonical Instagram profile URL to look up account details in Oriane's index. | $0.084 per call |
| [`oriane/instagram-profiles-search`](../models/oriane/instagram-profiles-search.md) | Search Oriane's indexed Instagram profiles, bios and follower counts. | from $0.42 per run, depending on parameters |
| [`oriane/tiktok-posts-search`](../models/oriane/tiktok-posts-search.md) | Search Oriane's indexed TikTok posts, captions and engagement. | from $0.42 per run, depending on parameters |
| [`oriane/tiktok-profile-lookup`](../models/oriane/tiktok-profile-lookup.md) | Pass a canonical TikTok profile URL to look up account details in Oriane's index. | $0.084 per call |
| [`oriane/tiktok-profiles-search`](../models/oriane/tiktok-profiles-search.md) | Search Oriane's indexed TikTok profiles, bios and follower counts. | from $0.42 per run, depending on parameters |
| [`oriane/youtube-posts-search`](../models/oriane/youtube-posts-search.md) | Search Oriane's indexed YouTube posts, captions and engagement. | from $0.42 per run, depending on parameters |
| [`oriane/youtube-profile-lookup`](../models/oriane/youtube-profile-lookup.md) | Pass a canonical YouTube profile URL to look up account details in Oriane's index. | $0.084 per call |
| [`oriane/youtube-profiles-search`](../models/oriane/youtube-profiles-search.md) | Search Oriane's indexed YouTube profiles, bios and follower counts. | from $0.42 per run, depending on parameters |
| [`oriane/youtube-video-lookup`](../models/oriane/youtube-video-lookup.md) | Resolve a canonical YouTube post/video URL against Oriane's index. | $0.084 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "oriane/instagram-posts-search"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
