# JustWatch Title Detail API: pricing, parameters and code examples

`justwatch/title-detail` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

After search_titles, or with a pasted justwatch.com URL.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/title-detail"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('justwatch/title-detail', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("justwatch/title-detail", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "justwatch/title-detail", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/justwatch/title-detail` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A justwatch.com title page URL (https://www.justwatch.com/us/movie/inception, /de/Film/Inception, /us/tv-show/slow-horses/season-1) or its site-relative path. The country prefix selects the default country.  |
| `country` | string |  | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$.  |
| `language` | string |  | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$.  |
| `title_id` | string |  | tm<n> movie, ts<n> show or tss<n> season id. Pattern: ^(tm\|ts\|tss)[0-9]{1,12}$.  |

## Details

Full record for a movie, show or season: titles, description, release date, runtime, age certification, production countries, genres, IMDb/TMDB/Wikidata ids, ratings, cast and directors, poster, backdrops, trailers, seasons (for shows), upcoming releases, streaming-chart rank, and the best offers for one country.

### When to use

After search_titles, or with a pasted justwatch.com URL. For offers in several countries use title_offers; for episodes use season_episodes with a season id from `seasons`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/title-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$. |
| `language` | string | No | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$. |
| `title_id` | string | No | tm<n> movie, ts<n> show or tss<n> season id. Pattern: ^(tm/ts/tss)[0-9]{1,12}$. |
| `url` | string | No | A justwatch.com title page URL (https://www.justwatch.com/us/movie/inception, /de/Film/Inception, /us/tv-show/slow-horses/season-1) or its site-relative path. The country prefix selects the default country. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "age_certification": "TV-MA",
  "backdrop_urls": [
    "https://images.justwatch.com/backdrop/272750278/s1920/slow-horses.jpg"
  ],
  "clips": [
    {
      "external_id": "O9ZJChzPn0U",
      "name": "Slow Horses — Official Trailer | Apple TV",
      "provider": "YOUTUBE",
      "url": "https://www.youtube.com/watch?v=O9ZJChzPn0U"
    }
  ],
  "country": "US",
  "credits": [
    {
      "character_name": "",
      "name": "Adam Randall",
      "person_id": 248792,
      "role": "DIRECTOR"
    }
  ],
  "external_ids": {
    "imdb_id": "tt33097212",
    "tmdb_id": "95480",
    "wikidata_id": "Q104880809"
  },
  "full_path": "/us/tv-show/slow-horses",
  "genres": [
    {
      "name": "Crime",
      "short_name": "crm"
    }
  ],
  "id": "ts131317",
  "language": "en",
  "max_offer_updated_at": "2026-10-02T21:54:30.254098Z",
  "object_id": 131317,
  "object_type": "SHOW",
  "observed_at_ms": 1790980294315,
  "offer_count": 8,
  "offers": [
    {
      "available_from": "2026-09-30T00:00:00Z",
      "available_to": null,
      "country": "US",
      "currency": "USD",
      "date_created": "2026-09-30",
      "element_count": 6,
      "id": "b2Z8dHMxMzEzMTc6VVM6YXRwOmZsYXRyYXRlOjRr",
      "monetization_type": "FLATRATE",
      "presentation_type": "_4K",
      "provider": {
        "clear_name": "Apple TV",
        "icon_url": "https://images.justwatch.com/icon/338367329/s100/appletvplus.jpeg",
        "package_id": 350,
        "short_name": "atp",
        "slug": "apple-tv-plus",
        "technical_name": "appletvplus"
      },
      "retail_price": null,
      "retail_price_value": null,
      "url": "https://tv.apple.com/us/episode/failures-contagious/umc.cmc.72legmwolm5ytctyq637r6x0?at=1000l3V2&ct=app_tvplus&itscg=30200&itsct=justwatch_tv&playableId=tvs...."
    }
  ],
  "original_release_date": "2022-04-01",
  "original_release_year": 2022,
  "original_title": "Slow Horses",
  "poster_url": "https://images.justwatch.com/poster/349310634/s332/slow-horses.jpg",
  "production_countries": [
    "GB"
  ],
  "runtime": 46,
  "scoring": {
    "imdb_score": 8.4,
    "imdb_votes": 160037,
    "jw_rating": 0.947973375419,
    "tmdb_popularity": 211.5623,
    "tmdb_score": 8,
    "tomato_meter": 98
  },
  "season_number": null,
  "seasons": [
    {
      "full_path": "/us/tv-show/slow-horses/season-6",
      "id": "tss469359",
      "is_released": true,
      "offer_count": 4,
      "season_number": 6,
      "title": "Season 6",
      "total_episode_count": 7,
      "url": "https://www.justwatch.com/us/tv-show/slow-horses/season-6"
    }
  ],
  "short_description": "Follow a dysfunctional team of MI5 agents—and their obnoxious boss, the notorious Jackson Lamb—as they navigate the espionage world's smoke and mirrors to de...",
  "show": null,
  "streaming_chart": {
    "days_in_top10": 190,
    "days_in_top100": 1056,
    "days_in_top1000": 1663,
    "days_in_top3": 53,
    "rank": 4,
    "top_rank": 1,
    "trend": "DOWN",
    "trend_difference": -1,
    "updated_at": "2026-10-02T21:17:29.342Z"
  },
  "title": "Slow Horses",
  "total_episode_count": null,
  "total_season_count": 6,
  "upcoming_releases": [
    {
      "label": "DATE",
      "provider": {
        "clear_name": "Apple TV",
        "package_id": 350,
        "short_name": "atp"
      },
      "release_date": "2026-10-07",
      "release_type": "DIGITAL"
    }
  ],
  "url": "https://www.justwatch.com/us/tv-show/slow-horses"
}
```

### Notes

- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/title-detail.json`](../../../catalog/models/justwatch/title-detail.json) · Store page: https://www.sandbase.ai/model/justwatch/title-detail
