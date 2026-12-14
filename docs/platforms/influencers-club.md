# Influencers.club API: 38 endpoints with pricing and code examples

Call 38 Influencers.club endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`influencers-club/content-details`](../models/influencers-club/content-details.md) | Post Details. | about $0.04 per call |
| [`influencers-club/content-posts`](../models/influencers-club/content-posts.md) | Creator Posts. | about $0.02 per call |
| [`influencers-club/creators-audience-overlap`](../models/influencers-club/creators-audience-overlap.md) | Audience Overlap. | about $0.5 per call |
| [`influencers-club/creators-connected-socials`](../models/influencers-club/creators-connected-socials.md) | Connected Socials. | about $0.25 per call |
| [`influencers-club/creators-enrich-analytics`](../models/influencers-club/creators-enrich-analytics.md) | Enrich by handle analytics. | about $0.4 per call |
| [`influencers-club/creators-enrich-full`](../models/influencers-club/creators-enrich-full.md) | Enrich by handle full. | about $0.5 per call |
| [`influencers-club/creators-enrich-profile`](../models/influencers-club/creators-enrich-profile.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/creators-enrich-raw`](../models/influencers-club/creators-enrich-raw.md) | Enrich by handle raw. | about $0.016 per call |
| [`influencers-club/dictionary-audience-brand-categories`](../models/influencers-club/dictionary-audience-brand-categories.md) | Audience Brand Categories. | about $0.001 per call |
| [`influencers-club/dictionary-audience-brand-names`](../models/influencers-club/dictionary-audience-brand-names.md) | Audience Brand Names. | about $0.001 per call |
| [`influencers-club/dictionary-audience-interests`](../models/influencers-club/dictionary-audience-interests.md) | Audience Interests. | about $0.001 per call |
| [`influencers-club/dictionary-audience-locations`](../models/influencers-club/dictionary-audience-locations.md) | Audience Locations. | about $0.001 per call |
| [`influencers-club/dictionary-brands`](../models/influencers-club/dictionary-brands.md) | Brands. | about $0.001 per call |
| [`influencers-club/dictionary-games`](../models/influencers-club/dictionary-games.md) | Twitch Games. | about $0.001 per call |
| [`influencers-club/dictionary-languages`](../models/influencers-club/dictionary-languages.md) | Languages. | about $0.001 per call |
| [`influencers-club/dictionary-locations`](../models/influencers-club/dictionary-locations.md) | Platform Locations. | about $0.001 per call |
| [`influencers-club/dictionary-niche`](../models/influencers-club/dictionary-niche.md) | Niche. | about $0.001 per call |
| [`influencers-club/dictionary-sub-niche`](../models/influencers-club/dictionary-sub-niche.md) | Sub-Niche. | about $0.001 per call |
| [`influencers-club/dictionary-yt-topics`](../models/influencers-club/dictionary-yt-topics.md) | Youtube Topics. | about $0.001 per call |
| [`influencers-club/facebook-creator-enrich`](../models/influencers-club/facebook-creator-enrich.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/instagram-connected-socials`](../models/influencers-club/instagram-connected-socials.md) | Connected Socials. | about $0.25 per call |
| [`influencers-club/instagram-creator-enrich`](../models/influencers-club/instagram-creator-enrich.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/instagram-creator-posts`](../models/influencers-club/instagram-creator-posts.md) | Creator Posts. | about $0.016 per call |
| [`influencers-club/instagram-post-details`](../models/influencers-club/instagram-post-details.md) | Post Details. | about $0.032 per call |
| [`influencers-club/linkedin-creator-enrich`](../models/influencers-club/linkedin-creator-enrich.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/pinterest-creator-enrich`](../models/influencers-club/pinterest-creator-enrich.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/tiktok-connected-socials`](../models/influencers-club/tiktok-connected-socials.md) | Connected Socials. | about $0.25 per call |
| [`influencers-club/tiktok-creator-enrich`](../models/influencers-club/tiktok-creator-enrich.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/tiktok-creator-posts`](../models/influencers-club/tiktok-creator-posts.md) | Creator Posts. | about $0.016 per call |
| [`influencers-club/tiktok-video-details`](../models/influencers-club/tiktok-video-details.md) | Post Details. | about $0.04 per call |
| [`influencers-club/twitch-connected-socials`](../models/influencers-club/twitch-connected-socials.md) | Connected Socials. | about $0.25 per call |
| [`influencers-club/twitch-creator-enrich`](../models/influencers-club/twitch-creator-enrich.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/x-connected-socials`](../models/influencers-club/x-connected-socials.md) | Connected Socials. | about $0.25 per call |
| [`influencers-club/x-creator-enrich`](../models/influencers-club/x-creator-enrich.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/youtube-connected-socials`](../models/influencers-club/youtube-connected-socials.md) | Connected Socials. | about $0.25 per call |
| [`influencers-club/youtube-creator-enrich`](../models/influencers-club/youtube-creator-enrich.md) | Enrich by handle profile. | about $0.1 per call |
| [`influencers-club/youtube-creator-posts`](../models/influencers-club/youtube-creator-posts.md) | Creator Posts. | about $0.016 per call |
| [`influencers-club/youtube-video-details`](../models/influencers-club/youtube-video-details.md) | Post Details. | about $0.04 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/content-details", "platform": "instagram", "post_id": "4017953995096374853"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
