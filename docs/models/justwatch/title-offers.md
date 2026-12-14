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

Streaming, rental and buy offers for one title in one or several countries in a single call, with the title's IMDb/TMDB ids. Address the title by JustWatch id, justwatch.com URL, or by an IMDb/TMDB id confirmed against a title search.

### When to use

The issue's core question: where can this movie or show be watched, per country. Pass `countries` for a multi-market comparison; one request serves every market.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/title-offers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "countries": [
    {
      "country": "US",
      "max_offer_updated_at": "2026-10-02T22:21:35.278213Z",
      "offer_count": 25,
      "offers": [
        {
          "available_from": "2022-01-01T05:00:00Z",
          "available_to": null,
          "country": "US",
          "currency": "USD",
          "date_created": "2022-09-16",
          "element_count": 0,
          "id": "b2Z8dG05MjY0MTpVUzpzb2Q6cmVudDpoZA==",
          "monetization_type": "RENT",
          "presentation_type": "HD",
          "provider": {
            "clear_name": "Spectrum On Demand",
            "icon_url": "https://images.justwatch.com/icon/305635208/s100/spectrumondemand.jpeg",
            "package_id": 486,
            "short_name": "sod",
            "slug": "spectrum-on-demand",
            "technical_name": "spectrumondemand"
          },
          "retail_price": "$3.99",
          "retail_price_value": 3.99,
          "url": "https://ondemand.spectrum.net/movies/7825626/inception/"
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
  "observed_at_ms": 1790980399052,
  "original_release_year": 2010,
  "poster_url": "https://images.justwatch.com/poster/302449148/s332/inception.jpg",
  "season_number": null,
  "show": null,
  "title": "Inception",
  "url": "https://www.justwatch.com/us/movie/inception"
}
```

### Notes

- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/title-offers.json`](../../../catalog/models/justwatch/title-offers.json) · Store page: https://www.sandbase.ai/model/justwatch/title-offers
