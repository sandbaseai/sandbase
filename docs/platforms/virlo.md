# Virlo API: 8 endpoints with pricing and code examples

Call 8 Virlo endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`virlo/creator-leaderboard`](../models/virlo/creator-leaderboard.md) | Who leads a niche on short-form platforms right now; combine with niche_benchmarks for context. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virlo%2Fcreator-leaderboard#inspect) |
| [`virlo/list-emerging-trends`](../models/virlo/list-emerging-trends.md) | What US short-form video is about right now (topical radar: news, celebrities, entertainment), or with `source: formats` which reusable… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virlo%2Flist-emerging-trends#inspect) |
| [`virlo/list-tiktok-slideshows`](../models/virlo/list-tiktok-slideshows.md) | Discovery of high-performing TikTok photo slideshows by region, category, format or hook type, with pagination. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virlo%2Flist-tiktok-slideshows#inspect) |
| [`virlo/list-top-videos`](../models/virlo/list-top-videos.md) | Post-level discovery of top short-form videos across TikTok, YouTube Shorts and Instagram Reels; `viral_today` for what is trending right… | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virlo%2Flist-top-videos#inspect) |
| [`virlo/list-trending-hashtags`](../models/virlo/list-trending-hashtags.md) | Which hashtags currently carry the most views across Virlo's tracked short-form posts. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virlo%2Flist-trending-hashtags#inspect) |
| [`virlo/list-viral-hooks`](../models/virlo/list-viral-hooks.md) | Hook templates for scripting short-form videos, by psychological category. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virlo%2Flist-viral-hooks#inspect) |
| [`virlo/list-winning-meta-ads`](../models/virlo/list-winning-meta-ads.md) | Which paid short-form creatives are currently running longest on Meta, with the Ad Library link to inspect them. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virlo%2Flist-winning-meta-ads#inspect) |
| [`virlo/niche-benchmarks`](../models/virlo/niche-benchmarks.md) | Baseline performance per niche to judge whether a post or creator is over- or under-performing. | [variable (reference: $0.01)](https://sandbaseai.github.io/cli/?model=virlo%2Fniche-benchmarks#inspect) |

## Quick start

[Preview `virlo/creator-leaderboard` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=virlo%2Fcreator-leaderboard) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "virlo/creator-leaderboard"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
