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

This API returns streaming, rental, purchase, and ad-supported viewing options for a movie or TV show in a specified country. It accepts either a TMDB ID combined with a media type, or a direct TMDB watch URL. The response includes provider metadata, presentation quality, prices, and direct outbound links.

### Use cases

- Displaying available streaming platforms and rental options on a movie detail page.
- Comparing purchase and rental pricing across multiple digital storefronts.
- Directing users to specific viewing platforms using deep links and provider URLs.
- Checking whether a TV show or movie is available to watch for free with ads in a specific region.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/get-watch-providers" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"media_type": "movie", "tmdb_id": 27205}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "country": "US",
  "justwatch_url": "https://www.justwatch.com/us/movie/inception",
  "media_type": "movie",
  "observed_at_ms": 1797263140146,
  "offers": [
    {
      "currency": "USD",
      "deep_link": "https://vix.com/es-es/detail/video-4943327",
      "justwatch_click_url": "https://click.justwatch.com/a?cx=eyJzY2hlbWEiOiJpZ2x1OmNvbS5zbm93cGxvd2FuYWx5dGljcy5zbm93cGxvdy9jb250ZXh0cy9qc29uc2NoZW1hLzEtMC0wIiwiZGF0YSI6W3sic2NoZW1hIjoi...",
      "justwatch_title_id": "tm92641",
      "presentation_type": "hd",
      "price": null,
      "provider_id": 457,
      "provider_logo_url": "https://media.themoviedb.org/t/p/original/ieJ55scAVrvboTpeJcZa3JlLIrS.png",
      "provider_name": "VIX ",
      "type": "ads"
    }
  ],
  "summary": "Inception is currently available to watch with ads, rent, and buy in the United States. JustWatch makes it easy to find out where you can legally watch your ...",
  "tmdb_id": 27205,
  "url": "https://www.themoviedb.org/movie/27205/watch?locale=US"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `country` | The two-letter ISO 3166-1 alpha-2 country code for which the availability offers apply. |
| `justwatch_url` | The direct URL to the title's landing page on JustWatch. |
| `observed_at_ms` | The Unix timestamp in milliseconds when the availability data was recorded. |
| `offers[].type` | The monetization model for the offer, such as ads, rent, buy, or stream. |
| `offers[].provider_name` | The display name of the streaming or retail platform offering the title. |
| `offers[].presentation_type` | The video resolution quality of the offer, such as sd or hd. |
| `offers[].price` | The cost of the offer as a numeric value, or null if it is free or ad-supported. |
| `offers[].currency` | The three-letter currency code associated with the offer price. |
| `offers[].deep_link` | The direct URL to the content on the provider's platform. |
| `summary` | A text summary describing the title's overall availability in the requested country. |

### Notes

- You can identify the target content by passing a combination of `media_type` and `tmdb_id`, or by providing a full `url` string pointing to the TMDB title page.
- The `country` parameter defaults to 'US' if omitted and must follow the two-letter ISO 3166-1 alpha-2 format.
- When no offers exist for a specified country, `offers` returns an empty array alongside a localized summary string explaining availability.
- To retrieve core metadata such as runtime and overview before checking availability, query [tmdb/get-title](/apis/tmdb/get-title).
- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/get-watch-providers.json`](../../../catalog/models/tmdb/get-watch-providers.json) · Store page: https://www.sandbase.ai/model/tmdb/get-watch-providers
