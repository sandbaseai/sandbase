# JustWatch API: 7 endpoints with pricing and code examples

Call 7 JustWatch endpoints through SandBase with one API key: no separate account, one balance, the same request format for every endpoint. Each page has the input schema, the price and curl / Python / TypeScript / Go examples.

| Endpoint | What it does | Price |
|---|---|---|
| [`justwatch/browse-titles`](../models/justwatch/browse-titles.md) | Catalog questions such as 'top Netflix movies in Germany' or 'what is streaming free in the UK'. | about $0.01 per call |
| [`justwatch/new-titles`](../models/justwatch/new-titles.md) | 'What came to Netflix in the US today', 'what arrives on Apple TV next week'. | about $0.01 per call |
| [`justwatch/providers`](../models/justwatch/providers.md) | To pick provider short names for browse_titles and new_titles, or to list a country's streaming services. | about $0.01 per call |
| [`justwatch/search-titles`](../models/justwatch/search-titles.md) | Start here to find a title id (tm…/ts…) or to check IMDb/TMDB ids; use title_offers for several countries at once and title_detail for the… | about $0.01 per call |
| [`justwatch/season-episodes`](../models/justwatch/season-episodes.md) | With a tss… season id from title_detail `seasons`. | about $0.01 per call |
| [`justwatch/title-detail`](../models/justwatch/title-detail.md) | After search_titles, or with a pasted justwatch.com URL. | about $0.01 per call |
| [`justwatch/title-offers`](../models/justwatch/title-offers.md) | The issue's core question: where can this movie or show be watched, per country. | about $0.01 per call |

## Quick start

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/browse-titles"}'
```

Get a key at [sandbase.ai](https://www.sandbase.ai/console). Back to [all platforms](README.md).
