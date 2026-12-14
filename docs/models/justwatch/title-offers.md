# JustWatch Title Offers API: pricing, parameters and code examples

`justwatch/title-offers` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

The issue's core question: where can this movie or show be watched, per country.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/title-offers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('justwatch/title-offers', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("justwatch/title-offers", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "justwatch/title-offers", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/justwatch/title-offers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A justwatch.com title page URL (https://www.justwatch.com/us/movie/inception, /de/Film/Inception, /us/tv-show/slow-horses/season-1) or its site-relative path. The country prefix selects the default country.  |
| `query` | string |  | Title text used to locate the title when `imdb_id` or `tmdb_id` is given.  |
| `imdb_id` | string |  | With `query`: the search result whose IMDb id matches is used. JustWatch has no direct lookup by IMDb id. Pattern: ^tt[0-9]{5,10}$.  |
| `tmdb_id` | string |  | With `query`: the search result whose TMDB id matches is used. Pattern: ^[0-9]{1,10}$.  |
| `language` | string |  | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$.  |
| `title_id` | string |  | JustWatch node id: tm<n> movie, ts<n> show, tss<n> season, tse<n> episode. Returned as `id` by every function. Pattern: ^(tm\|ts\|tss\|tse)[0-9]{1,12}$.  |
| `countries` | array |  | Countries to return offers for; default the URL's country or US.  |
| `all_variants` | boolean |  | true returns every offer variant (each quality per provider); false the best one per provider and monetization type.  |
| `monetization_types` | array |  | Keep only these offer types; default all.  |

## Details

The JustWatch Title Offers API returns streaming, rental, purchase, and theatrical availability for a single movie, show, season, or episode across one or multiple countries in a single request. It identifies titles using a native JustWatch ID, a justwatch.com URL, or an IMDb/TMDB ID combined with a search query. The response includes direct streaming URLs, pricing, video quality, provider details, and external platform IDs.

### Use cases

- Displaying real-time streaming, rental, and purchase links on a movie or TV show detail page.
- Comparing regional streaming platform availability and subscription requirements across multiple countries.
- Monitoring digital rental and purchase price changes for a specific title across different video stores.
- Linking external media catalogs by mapping IMDb or TMDB identifiers to active provider playback links.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/title-offers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"title_id": "tm92641"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `all_variants` | boolean | No | true returns every offer variant (each quality per provider); false the best one per provider and monetization type. |
| `countries` | array<string> | No | Countries to return offers for; default the URL's country or US. |
| `imdb_id` | string | No | With `query`: the search result whose IMDb id matches is used. JustWatch has no direct lookup by IMDb id. Pattern: ^tt[0-9]{5,10}$. |
| `language` | string | No | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$. |
| `monetization_types` | array<string> | No | Keep only these offer types; default all. |
| `query` | string | No | Title text used to locate the title when `imdb_id` or `tmdb_id` is given. |
| `title_id` | string | No | JustWatch node id: tm<n> movie, ts<n> show, tss<n> season, tse<n> episode. Returned as `id` by every function. Pattern: ^(tm/ts/tss/tse)[0-9]{1,12}$. |
| `tmdb_id` | string | No | With `query`: the search result whose TMDB id matches is used. Pattern: ^[0-9]{1,10}$. |
| `url` | string | No | A justwatch.com title page URL (https://www.justwatch.com/us/movie/inception, /de/Film/Inception, /us/tv-show/slow-horses/season-1) or its site-relative path. The country prefix selects the default country. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "countries": [
    {
      "country": "US",
      "max_offer_updated_at": "2026-12-14T14:33:09.430931Z",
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
      ]
    }
  ],
  "episode_number": null,
  "external_ids": {
    "imdb_id": "tt1375666",
    "tmdb_id": "27205",
    "wikidata_id": "Q25188"
  },
  "full_path": "/us/movie/inception",
  "id": "tm92641",
  "language": "en",
  "object_id": 92641,
  "object_type": "MOVIE",
  "observed_at_ms": 1797263010787,
  "original_release_year": 2010,
  "poster_url": "https://images.justwatch.com/poster/302449148/s332/inception.jpg",
  "season_number": null,
  "show": null,
  "title": "Inception",
  "url": "https://www.justwatch.com/us/movie/inception"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `id` | The JustWatch node identifier for the media item, prefixed with node types such as 'tm' for movies or 'ts' for TV shows. |
| `title` | The localized title of the movie, series, season, or episode. |
| `external_ids.imdb_id` | The title's IMDb identifier, formatted with the 'tt' prefix. |
| `countries[].country` | The two-letter ISO country code for which the nested offers apply. |
| `countries[].offers[].monetization_type` | The access model required to view the title, such as 'FLATRATE', 'RENT', 'BUY', 'ADS', or 'CINEMA'. |
| `countries[].offers[].presentation_type` | The video resolution or presentation format of the offer, such as 'HD', 'SD', or '4K'. |
| `countries[].offers[].retail_price_value` | The numerical retail price for renting or purchasing the title, expressed in the local currency. |
| `countries[].offers[].url` | The direct deep link to the title on the streaming service or digital store. |
| `countries[].offers[].provider.clear_name` | The human-readable brand name of the streaming or retail platform. |

### Notes

- Direct lookup by `imdb_id` or `tmdb_id` requires providing the `query` parameter containing the title text to verify the match against search results.
- Setting `all_variants` to `false` returns only the highest quality stream per provider and monetization type, while `true` lists every available resolution tier.
- To resolve unknown title IDs before requesting offers, find titles using [justwatch/search-titles](/apis/justwatch/search-titles) or retrieve full catalog metadata using [justwatch/title-detail](/apis/justwatch/title-detail).
- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/title-offers.json`](../../../catalog/models/justwatch/title-offers.json) · Store page: https://www.sandbase.ai/model/justwatch/title-offers
