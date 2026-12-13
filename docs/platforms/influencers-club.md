# Influencers.club API: 11 endpoints with pricing and code examples

Call 11 Influencers.club endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`influencers-club/dictionary-audience-brand-categories`](../models/influencers-club/dictionary-audience-brand-categories.md) | Audience Brand Categories. | $0.001 per call |
| [`influencers-club/dictionary-audience-brand-names`](../models/influencers-club/dictionary-audience-brand-names.md) | Audience Brand Names. | $0.001 per call |
| [`influencers-club/dictionary-audience-interests`](../models/influencers-club/dictionary-audience-interests.md) | Audience Interests. | $0.001 per call |
| [`influencers-club/dictionary-audience-locations`](../models/influencers-club/dictionary-audience-locations.md) | Audience Locations. | $0.001 per call |
| [`influencers-club/dictionary-brands`](../models/influencers-club/dictionary-brands.md) | Brands. | $0.001 per call |
| [`influencers-club/dictionary-games`](../models/influencers-club/dictionary-games.md) | Twitch Games. | $0.001 per call |
| [`influencers-club/dictionary-languages`](../models/influencers-club/dictionary-languages.md) | Languages. | $0.001 per call |
| [`influencers-club/dictionary-locations`](../models/influencers-club/dictionary-locations.md) | Platform Locations. | $0.001 per call |
| [`influencers-club/dictionary-niche`](../models/influencers-club/dictionary-niche.md) | Niche. | $0.001 per call |
| [`influencers-club/dictionary-sub-niche`](../models/influencers-club/dictionary-sub-niche.md) | Sub-Niche. | $0.001 per call |
| [`influencers-club/dictionary-yt-topics`](../models/influencers-club/dictionary-yt-topics.md) | Youtube Topics. | $0.001 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "influencers-club/dictionary-audience-brand-categories"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
