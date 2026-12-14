# TMDB Get Watch Providers API: pricing, parameters and code examples

`tmdb/get-watch-providers` · data API · TMDB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Streaming availability: where to stream, rent or buy a title in a given country (ISO 3166-1 alpha-2, default US).

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tmdb/get-watch-providers"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tmdb/get-watch-providers', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tmdb/get-watch-providers", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tmdb/get-watch-providers", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/tmdb/get-watch-providers` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A themoviedb.org movie or TV URL; alternative to media_type + tmdb_id.  |
| `country` | string |  | ISO 3166-1 alpha-2 country whose offers to list; default US. Pattern: ^[A-Za-z]{2}$.  |
| `tmdb_id` | number |  | Tmdb id.  |
| `media_type` | string |  | Media type.  |

## Details

Where a movie or TV show can be watched in one country, as TMDB's JustWatch-powered watch panel lists it: stream, free, ads, rent and buy offers with provider name and JustWatch provider id, presentation quality (SD/HD/4K), price and currency where the panel shows one, the JustWatch click-out link and the JustWatch title page. A title with no offers in that country returns an empty list with the panel's own sentence.

### When to use

Streaming availability: where to stream, rent or buy a title in a given country (ISO 3166-1 alpha-2, default US).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/get-watch-providers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `country` | string | No | ISO 3166-1 alpha-2 country whose offers to list; default US. Pattern: ^[A-Za-z]{2}$. |
| `media_type` | string | No | Media type. |
| `tmdb_id` | number | No | Tmdb id. |
| `url` | string | No | A themoviedb.org movie or TV URL; alternative to media_type + tmdb_id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "justwatch_url": "https://www.justwatch.com/us/movie/verity",
  "media_type": "movie",
  "observed_at_ms": 1791923478001,
  "offers": [
    {
      "currency": "USD",
      "deep_link": "https://athome.fandango.com/content/browse/details/Verity/5209189",
      "justwatch_click_url": "https://click.justwatch.com/a?cx=eyJzY2hlbWEiOiJpZ2x1OmNvbS5zbm93cGxvd2FuYWx5dGljcy5zbm93cGxvdy9jb250ZXh0cy9qc29uc2NoZW1hLzEtMC0wIiwiZGF0YSI6W3sic2NoZW1hIjoi...",
      "justwatch_title_id": "tm1562625",
      "presentation_type": "4k",
      "price": 24.99,
      "provider_id": 7,
      "provider_logo_url": "https://media.themoviedb.org/t/p/original/wpOt6x0dRxTrIzuBosto4LGd7E9.png",
      "provider_name": "Fandango At Home",
      "type": "buy"
    }
  ],
  "summary": "Verity is currently available to buy in the United States. JustWatch makes it easy to find out where you can legally watch your favorite movies & TV shows on...",
  "tmdb_id": 1283515,
  "url": "https://www.themoviedb.org/movie/1283515/watch?locale=US"
}
```

### Notes

- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/get-watch-providers.json`](../../../catalog/models/tmdb/get-watch-providers.json) · Store page: https://www.sandbase.ai/model/tmdb/get-watch-providers
