# JustWatch Title Detail API: pricing, parameters and code examples

`justwatch/title-detail` · data API · JustWatch · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

After search_titles, or with a pasted justwatch.com URL.

## Pricing

- **$0.01 per call** (USD)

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "1bfec6eee82403cbcba3fe56e4f0a0f6a757fdceb7f71bb1a7e7b0f08952c12b",
      "capability": "streaming-availability/title_detail",
      "error": {
        "code": "missing_option",
        "message": "streaming-availability/title_detail requires one of title_id or url.",
        "status": 400
      },
      "feedbackRef": "aZpNfm4fsr_",
      "feedbackToken": "v1.WyIxYmZlYzZlZWU4MjQwM2NiY2JhM2ZlNTZlNGYwYTBmNmE3NTdmZGNlYjdmNzFiYjFhN2U3YjBmMDg5NTJjMTJiIiwianVzdHdhdGNoLWNvbSIsInN0cmVhbWluZy1hdmFpbGFiaWxpdHkvdGl0bGVfZG...",
      "provider": "justwatch-com"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from JustWatch through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/title-detail.json`](../../../catalog/models/justwatch/title-detail.json) · Store page: https://www.sandbase.ai/model/justwatch/title-detail
