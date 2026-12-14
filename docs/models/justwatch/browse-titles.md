# JustWatch Browse Titles API: pricing, parameters and code examples

`justwatch/browse-titles` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Catalog questions such as 'top Netflix movies in Germany' or 'what is streaming free in the UK'.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/browse-titles"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('justwatch/browse-titles', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("justwatch/browse-titles", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "justwatch/browse-titles", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/justwatch/browse-titles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sort` | string |  | Sort.  |
| `first` | number |  | Page size.  |
| `cursor` | string |  | `next_cursor` from the previous page. Pattern: ^[A-Za-z0-9+/=_-]{1,64}$.  |
| `genres` | array |  | Genre short names as returned in `genres` (act, cmy, drm, hrr, scf, ...).  |
| `country` | string |  | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$.  |
| `language` | string |  | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$.  |
| `providers` | array |  | Provider short names (nfx, amp, atp, ...) from `providers`.  |
| `object_types` | array |  | Object types.  |
| `release_year_max` | number |  | Release year max.  |
| `release_year_min` | number |  | Release year min.  |
| `age_certifications` | array |  | Age certifications.  |
| `monetization_types` | array |  | Monetization types.  |

## Details

This API returns a list of movies and TV shows from a specified country's catalog based on filtering and sorting parameters. It accepts criteria including streaming providers, content type, genres, release years, monetization models, and sort orders. Each entry includes metadata, aggregate ratings, external database IDs, and active streaming offers.

### Use cases

- Find the most popular movies currently streaming on Netflix in Germany.
- Retrieve top-rated sci-fi titles available across select subscription services in the UK.
- Filter and display 4K streaming releases by genre and age certification for a regional platform.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/browse-titles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `age_certifications` | array<string> | No | Age certifications. |
| `country` | string | No | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$. |
| `cursor` | string | No | `next_cursor` from the previous page. Pattern: ^[A-Za-z0-9+/=_-]{1,64}$. |
| `first` | number | No | Page size. |
| `genres` | array<string> | No | Genre short names as returned in `genres` (act, cmy, drm, hrr, scf, ...). |
| `language` | string | No | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$. |
| `monetization_types` | array<string> | No | Monetization types. |
| `object_types` | array<string> | No | Object types. |
| `providers` | array<string> | No | Provider short names (nfx, amp, atp, ...) from `providers`. |
| `release_year_max` | number | No | Release year max. |
| `release_year_min` | number | No | Release year min. |
| `sort` | string | No | Sort. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "items": [
    {
      "external_ids": {
        "imdb_id": "tt9813792",
        "tmdb_id": "124364",
        "wikidata_id": "Q107072432"
      },
      "full_path": "/us/tv-show/from",
      "genres": [
        {
          "name": "Drama",
          "short_name": "drm"
        }
      ],
      "id": "ts287292",
      "object_id": 287292,
      "object_type": "SHOW",
      "offer_count": 24,
      "offers": [
        {
          "available_from": "2023-01-15T00:01:00Z",
          "available_to": null,
          "country": "US",
          "currency": "USD",
          "date_created": "2026-06-28",
          "element_count": 4,
          "id": "b2Z8dHMyODcyOTI6VVM6ZnV2OmZsYXRyYXRlOmhk",
          "monetization_type": "FLATRATE",
          "presentation_type": "HD",
          "provider": {
            "clear_name": "fuboTV",
            "icon_url": "https://images.justwatch.com/icon/316727345/s100/fubotv.jpeg",
            "package_id": 257,
            "short_name": "fuv",
            "slug": "fubotv",
            "technical_name": "fubotv"
          },
          "retail_price": null,
          "retail_price_value": null,
          "url": "https://www.fubo.tv/welcome/series/124017319/from/?irmp=1206980&irad=599307&season=1"
        }
      ],
      "original_release_year": 2022,
      "poster_url": "https://images.justwatch.com/poster/344518661/s332/from.jpg",
      "runtime": 51,
      "scoring": {
        "imdb_score": 7.7,
        "imdb_votes": 220475,
        "jw_rating": 0.905273297363,
        "tmdb_popularity": 171.0089,
        "tmdb_score": 8.487,
        "tomato_meter": 96
      },
      "short_description": "Unravel the mystery of a nightmarish town in middle America that traps all those who enter. As the unwilling residents fight to keep a sense of normalcy and ...",
      "title": "FROM",
      "url": "https://www.justwatch.com/us/tv-show/from",
      "watch_now_offer": {
        "available_from": null,
        "available_to": null,
        "country": "US",
        "currency": "USD",
        "date_created": "2026-10-20",
        "element_count": 3,
        "id": "b2Z8dHMyODcyOTI6VVM6bmZ4OmZsYXRyYXRlOjRr",
        "monetization_type": "FLATRATE",
        "presentation_type": "_4K",
        "provider": {
          "clear_name": "Netflix",
          "icon_url": "https://images.justwatch.com/icon/207360008/s100/netflix.jpeg",
          "package_id": 8,
          "short_name": "nfx",
          "slug": "netflix",
          "technical_name": "netflix"
        },
        "retail_price": null,
        "retail_price_value": null,
        "url": "https://www.netflix.com/title/81446288"
      }
    }
  ],
  "language": "en",
  "next_cursor": "MjA=",
  "observed_at_ms": 1797167836293,
  "sort": "POPULAR",
  "total_count": 207109
}
```

### Response fields

| Field | Meaning |
|---|---|
| `country` | The two-letter ISO 3166-1 alpha-2 country code representing the catalog region. |
| `items[].title` | The display title of the movie or television show. |
| `items[].object_type` | The type of media item, such as SHOW or MOVIE. |
| `items[].original_release_year` | The calendar year the title was first released. |
| `items[].external_ids.imdb_id` | The IMDb identifier for the title, prefixed with 'tt'. |
| `items[].scoring.imdb_score` | The aggregate IMDb rating score on a 10-point scale. |
| `items[].offers[].monetization_type` | The access model for the offer, such as FLATRATE or ADS. |
| `items[].offers[].presentation_type` | The video resolution quality of the offer, such as HD or _4K. |
| `items[].offers[].provider.clear_name` | The human-readable name of the streaming platform providing the offer. |
| `items[].watch_now_offer.url` | Direct deep link URL to watch the title on the selected provider's service. |

### Notes

- Provider short codes passed to the `providers` parameter can be resolved using [justwatch/providers](/apis/justwatch/providers).
- Pagination uses cursor-based navigation; pass the returned cursor string into the `cursor` request parameter along with `first` to control page size.
- The `country` parameter requires an uppercase two-letter ISO 3166-1 alpha-2 code, while `language` expects a lowercase two-letter ISO 639-1 code.
- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/browse-titles.json`](../../../catalog/models/justwatch/browse-titles.json) · Store page: https://www.sandbase.ai/model/justwatch/browse-titles
