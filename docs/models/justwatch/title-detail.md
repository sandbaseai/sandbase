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

This API retrieves full metadata, external identifiers, media assets, and regional streaming offers for a single movie, TV show, or season. Requests require either a JustWatch title ID (`title_id`) or a JustWatch web page URL (`url`). Optional parameters allow filtering offers by country code and localizing text fields into specific languages.

### Use cases

- Displaying comprehensive media detail pages with synopses, cast lists, trailers, and ratings.
- Mapping JustWatch records to external databases using IMDb, TMDB, or Wikidata identifiers.
- Checking localized streaming, rental, and purchase availability for a title within a specific country.
- Extracting season metadata for a show to prepare for episode-level lookups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/title-detail" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title_id": "tm92641"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "age_certification": "TV-14",
  "backdrop_urls": [
    "https://images.justwatch.com/backdrop/275196554/s1920/inception.jpg"
  ],
  "clips": [
    {
      "external_id": "YoHD9XEInc0",
      "name": "Inception (2010) Official Trailer #1 - Christopher Nolan Movie HD",
      "provider": "YOUTUBE",
      "url": "https://www.youtube.com/watch?v=YoHD9XEInc0"
    }
  ],
  "country": "US",
  "credits": [
    {
      "character_name": "",
      "name": "Christopher Nolan",
      "person_id": 1725,
      "role": "DIRECTOR"
    }
  ],
  "external_ids": {
    "imdb_id": "tt1375666",
    "tmdb_id": "27205",
    "wikidata_id": "Q25188"
  },
  "full_path": "/us/movie/inception",
  "genres": [
    {
      "name": "Mystery & Thriller",
      "short_name": "trl"
    }
  ],
  "id": "tm92641",
  "language": "en",
  "max_offer_updated_at": "2026-12-14T14:33:09.430931Z",
  "object_id": 92641,
  "object_type": "MOVIE",
  "observed_at_ms": 1797263010902,
  "offer_count": 30,
  "offers": [
    {
      "available_from": null,
      "available_to": null,
      "country": "US",
      "currency": "USD",
      "date_created": "2026-12-01",
      "element_count": 0,
      "id": "b2Z8dG05MjY0MTpVUzp2aXg6YWRzOmhk",
      "monetization_type": "ADS",
      "presentation_type": "HD",
      "provider": {
        "clear_name": "VIX ",
        "icon_url": "https://images.justwatch.com/icon/306191612/s100/vixtv.jpeg",
        "package_id": 457,
        "short_name": "vix",
        "slug": "vix",
        "technical_name": "vixtv"
      },
      "retail_price": null,
      "retail_price_value": null,
      "url": "https://vix.com/es-es/detail/video-4943327"
    }
  ],
  "original_release_date": "2010-07-14",
  "original_release_year": 2010,
  "original_title": "Inception",
  "poster_url": "https://images.justwatch.com/poster/302449148/s332/inception.jpg",
  "production_countries": [
    "GB"
  ],
  "runtime": 148,
  "scoring": {
    "imdb_score": 8.8,
    "imdb_votes": 2897682,
    "jw_rating": 0.970493539134,
    "tmdb_popularity": 58.7796,
    "tmdb_score": 8.373,
    "tomato_meter": 86
  },
  "season_number": null,
  "seasons": [],
  "short_description": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a CEO, but hi...",
  "show": null,
  "streaming_chart": null,
  "title": "Inception",
  "total_episode_count": null,
  "total_season_count": null,
  "upcoming_releases": [],
  "url": "https://www.justwatch.com/us/movie/inception"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | Unique JustWatch identifier formatted with a prefix indicating content type (`tm` for movie, `ts` for show, `tss` for season) followed by an integer. |
| `runtime` | Total duration of the title expressed in minutes. |
| `external_ids.imdb_id` | Standard IMDb title identifier prefixed with `tt`. |
| `credits[].role` | Production role of the credited person, such as `DIRECTOR` or `ACTOR`. |
| `scoring.imdb_score` | Average user rating score on IMDb on a 10-point scale. |
| `offers[].monetization_type` | Access model for the streaming offer, such as `ADS`, `RENT`, `BUY`, `FLATRATE`, or `CINEMA`. |
| `offers[].retail_price_value` | Numerical price to access the offer in the currency specified by `offers[].currency`. |
| `clips[].url` | Direct URL to a video clip or trailer hosted on a third-party platform like YouTube. |

### Notes

- Titles can be queried by `title_id` matching `^(tm|ts|tss)[0-9]{1,12}$` or via a direct JustWatch path using the `url` parameter.
- The `offers` array only contains purchasing and streaming options for the single country specified in the `country` parameter (defaults to the country encoded in the URL or US).
- To retrieve availability across multiple regions, use [justwatch/title-offers](/apis/justwatch/title-offers).
- For series content, individual episode details are not returned here; use season IDs from the `seasons` array with [justwatch/season-episodes](/apis/justwatch/season-episodes).
- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/title-detail.json`](../../../catalog/models/justwatch/title-detail.json) · Store page: https://www.sandbase.ai/model/justwatch/title-detail
