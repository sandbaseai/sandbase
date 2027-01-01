# Luma models and data APIs on SandBase · Pricing and examples

2 models · 3 data APIs

Choose a category, then open an ID for pricing, inputs and code examples.

- [Data APIs (3)](#data-apis)
- [Video models (2)](#video-models)
- [Quick start](#quick-start)

## Data APIs

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`luma/discover-events`](../models/luma/discover-events.md) | Find upcoming tech, AI, crypto, or local city events listed on Luma Discover. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=luma%2Fdiscover-events#inspect) |
| [`luma/list-discover-places`](../models/luma/list-discover-places.md) | Look up valid place_api_id or category_slug values before calling discover_events. | [variable (reference: $0.002)](https://sandbaseai.github.io/cli/?model=luma%2Flist-discover-places#inspect) |
| [`luma/resolve-url`](../models/luma/resolve-url.md) | Look up any Luma URL or slug to retrieve its underlying entity type, internal API ID, title, and description for events, calendars, or… | [variable (reference: $0.001)](https://sandbaseai.github.io/cli/?model=luma%2Fresolve-url#inspect) |

## Video models

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`luma/ray/3.2/image-to-video`](../models/luma/ray/3.2/image-to-video.md) | Agent Ray 3.2 by Luma - animate still images into dynamic videos with AI. Transform photos into cinematic clips with natural motion,… | [$0.5–$12 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=luma%2Fray%2F3.2%2Fimage-to-video#inspect) |
| [`luma/ray/3.2/text-to-video`](../models/luma/ray/3.2/text-to-video.md) | Luma Ray 3.2 Text to Video generates a 5 or 10 second clip from a text prompt at 540p, 720p, or 1080p, with an optional seamless loop or… | [$0.5–$4 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=luma%2Fray%2F3.2%2Ftext-to-video#inspect) |

## Quick start

[Preview `luma/discover-events` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=luma%2Fdiscover-events) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "luma/discover-events"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
