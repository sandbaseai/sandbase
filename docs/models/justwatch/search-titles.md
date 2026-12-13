# JustWatch Search Titles API: pricing, parameters and code examples

`justwatch/search-titles` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Start here to find a title id (tm…/ts…) or to check IMDb/TMDB ids; use title_offers for several countries at once and title_detail for the full record.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "justwatch/search-titles", "query": "inception"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('justwatch/search-titles', {'query': 'inception'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("justwatch/search-titles", {
  "query": "inception"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "justwatch/search-titles", sandbase.Params{
	"query": "inception",
})
```

Same call via the path form: `POST /v1/api/justwatch/search-titles` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `first` | number |  | Page size.  |
| `query` | string | yes | Free text; JustWatch does not resolve IMDb or TMDB ids as queries.  |
| `cursor` | string |  | `next_cursor` from the previous page. Pattern: ^[A-Za-z0-9+/=_-]{1,64}$.  |
| `country` | string |  | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$.  |
| `language` | string |  | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$.  |
| `object_types` | array |  | Restrict to movies or shows; default both.  |

## Details

Search movies and TV shows by title text for one country; each hit carries its JustWatch id, IMDb/TMDB/Wikidata ids, ratings and the best offer per provider and monetization type in that country.

### When to use

Start here to find a title id (tm…/ts…) or to check IMDb/TMDB ids; use title_offers for several countries at once and title_detail for the full record.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/justwatch/search-titles" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "inception"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | ISO 3166-1 alpha-2 country whose catalog and offers are returned (US, DE, GB, BR, ...). A GraphQL argument on JustWatch, not a proxy property. Pattern: ^[A-Z]{2}$. |
| `cursor` | string | No | `next_cursor` from the previous page. Pattern: ^[A-Za-z0-9+/=_-]{1,64}$. |
| `first` | number | No | Page size. |
| `language` | string | No | ISO 639-1 language for titles, descriptions and genre names (en, de, fr, ...). Pattern: ^[a-z]{2}$. |
| `object_types` | array<string> | No | Restrict to movies or shows; default both. |
| `query` | string | Yes | Free text; JustWatch does not resolve IMDb or TMDB ids as queries. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "items": [
    {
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
      "object_id": 92641,
      "object_type": "MOVIE",
      "offer_count": 29,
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
      "original_release_year": 2010,
      "poster_url": "https://images.justwatch.com/poster/302449148/s332/inception.jpg",
      "runtime": 148,
      "scoring": {
        "imdb_score": 8.8,
        "imdb_votes": 2897397,
        "jw_rating": 0.97048744334,
        "tmdb_popularity": 58.7796,
        "tmdb_score": 8.373,
        "tomato_meter": 86
      },
      "short_description": "A thief who steals corporate secrets through the use of dream-sharing technology is given the inverse task of planting an idea into the mind of a CEO, but hi...",
      "title": "Inception",
      "url": "https://www.justwatch.com/us/movie/inception"
    }
  ],
  "language": "en",
  "next_cursor": "MjA=",
  "observed_at_ms": 1797167835297,
  "query": "inception",
  "total_count": 52
}
```

### Notes

- Data comes from JustWatch through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/search-titles.json`](../../../catalog/models/justwatch/search-titles.json) · Store page: https://www.sandbase.ai/model/justwatch/search-titles
