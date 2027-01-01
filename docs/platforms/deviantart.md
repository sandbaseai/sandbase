# DeviantArt API: 8 endpoints with pricing and code examples

Call 8 DeviantArt endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price · check with CLI |
|---|---|---|
| [`deviantart/artwork-detail`](../models/deviantart/artwork-detail.md) | Get detailed metadata, media links, artist information, and engagement counts for a DeviantArt artwork using its web address. | [$0.003605 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=deviantart%2Fartwork-detail#inspect) |
| [`deviantart/gallery`](../models/deviantart/gallery.md) | List gallery artworks from a DeviantArt profile with image URLs, metadata, and post dates using an artist username. | [$0.002084–$0.008336 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=deviantart%2Fgallery#inspect) |
| [`deviantart/popular`](../models/deviantart/popular.md) | List popular artwork and deviations from DeviantArt with optional category filtering. Returns deviation details, author metadata, and… | [$0.002084–$0.008336 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=deviantart%2Fpopular#inspect) |
| [`deviantart/profile`](../models/deviantart/profile.md) | Get public profile details for a DeviantArt artist using their username. | [$0.002084 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=deviantart%2Fprofile#inspect) |
| [`deviantart/search`](../models/deviantart/search.md) | Search artwork on DeviantArt by keywords and optional medium categories. Returns matching deviation items with image links, artist… | [$0.002084–$0.008336 per run in these examples (actual price may fall outside this range)](https://sandbaseai.github.io/cli/?model=deviantart%2Fsearch#inspect) |
| [`deviantart/search-artworks`](../models/deviantart/search-artworks.md) | Search DeviantArt artworks by keyword to retrieve image links, metadata, and artist profiles. Returns up to 60 ranked results per page. | [$0.216 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=deviantart%2Fsearch-artworks#inspect) |
| [`deviantart/user-gallery`](../models/deviantart/user-gallery.md) | List artwork submissions from a DeviantArt creator's public gallery using a username or profile URL. Returns up to 60 items per page… | [$0.216 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=deviantart%2Fuser-gallery#inspect) |
| [`deviantart/user-info`](../models/deviantart/user-info.md) | Look up public profile metrics and metadata for a DeviantArt creator using their username or profile URL. | [$0.003605 per run in this example (actual price may vary)](https://sandbaseai.github.io/cli/?model=deviantart%2Fuser-info#inspect) |

## Quick start

[Preview `deviantart/artwork-detail` and its catalog price](https://sandbaseai.github.io/cli/catalog/#filters=q=deviantart%2Fartwork-detail) without an API key or a model call.

The curl command below sends a live request and may incur charges.

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "deviantart/artwork-detail", "url": "https://www.deviantart.com/yuumei/art/Star-Projector-Kickstarter-now-live%21-1322836704"}'
```

[Get an API key](https://www.sandbase.ai/console/keys). Back to [all platforms](README.md).
