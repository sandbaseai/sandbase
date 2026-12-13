# JustWatch Title Offers API: pricing, parameters and code examples

`justwatch/title-offers` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

The issue's core question: where can this movie or show be watched, per country.

## Pricing

- **$0.01 per call** (USD)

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

This API retrieves streaming, rental, and purchase offers for a movie, show, season, or episode across one or more countries in a single request. Requests require a title identifier, supplied via a JustWatch title ID, a JustWatch URL, or a text search query paired with an IMDb or TMDB ID. Responses can be filtered by country, language, monetization model, and video quality variant.

### Use cases

- Compare subscription streaming availability for a movie across multiple geographic regions.
- Find all rental and purchase platforms offering a specific film along with available quality tiers.
- Verify whether a TV show season or episode is available on a specific provider using its JustWatch URL.
- Look up current viewing options for a title using an IMDb identifier matched against a search query.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "664223298bd82c5c5f1a41c9e6c822f5044869c9cdecfcf69c36e33113356bb7",
      "capability": "streaming-availability/title_offers",
      "error": {
        "code": "missing_option",
        "message": "streaming-availability/title_offers requires one of title_id or url or imdb_id or query or tmdb_id.",
        "status": 400
      },
      "feedbackRef": "atK7d8d77x6",
      "feedbackToken": "v1.WyI2NjQyMjMyOThiZDgyYzVjNWYxYTQxYzllNmM4MjJmNTA0NDg2OWM5Y2RlY2ZjZjY5YzM2ZTMzMTEzMzU2YmI3IiwianVzdHdhdGNoLWNvbSIsInN0cmVhbWluZy1hdmFpbGFiaWxpdHkvdGl0bGVfb2...",
      "provider": "justwatch-com"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier for the request operation. |
| `alexandria[].capability` | The specific capability name invoked for the query. |
| `alexandria[].error.code` | Machine-readable error classification code returned when validation fails. |
| `alexandria[].error.message` | Human-readable explanation of why the request could not be processed. |
| `alexandria[].error.status` | HTTP-style status code representing the error outcome. |
| `alexandria[].feedbackRef` | Reference alphanumeric identifier for tracing and reporting support issues. |
| `alexandria[].feedbackToken` | Encoded diagnostic token representing the request context. |
| `alexandria[].provider` | Identifier of the backend data provider serving the request. |

### Notes

- Every request requires at least one title identifier: `title_id`, `url`, or `query` combined with `imdb_id` or `tmdb_id`.
- Direct lookup by `imdb_id` or `tmdb_id` alone is not supported and must be accompanied by `query`, or resolved first using [justwatch/search-titles](/apis/justwatch/search-titles).
- Target node IDs in `title_id` require a standard prefix: `tm` for movies, `ts` for shows, `tss` for seasons, and `tse` for episodes.
- Setting `all_variants` to true returns every resolution option per provider, whereas false limits results to the single best quality tier per monetization type.
- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/title-offers.json`](../../../catalog/models/justwatch/title-offers.json) · Store page: https://www.sandbase.ai/model/justwatch/title-offers
