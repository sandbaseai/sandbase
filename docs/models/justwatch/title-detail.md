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

This API returns detailed metadata for a movie, TV show, or season, including overviews, ratings, external IDs (IMDb, TMDB, Wikidata), cast, crew, and regional streaming offers. Requests require either a JustWatch title ID or a JustWatch page URL. Optional parameters allow localizing text content and selecting the country for streaming availability.

### Use cases

- Retrieve complete metadata, cast members, and external database IDs for a movie found via search.
- Display available streaming, rental, and purchase platforms for a title within a specific country.
- Extract season identifiers for a television show to prepare subsequent episode queries.
- Resolve a pasted JustWatch title URL directly into structured media metadata.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex-encoded string identifying the execution attempt. |
| `alexandria[].capability` | Identifier of the specific provider capability executed. |
| `alexandria[].error.code` | Machine-readable error code explaining why the query could not be completed. |
| `alexandria[].error.message` | Human-readable explanation of the validation or processing failure. |
| `alexandria[].error.status` | HTTP status code representing the error state. |
| `alexandria[].feedbackRef` | Reference identifier for debugging and tracing request logs. |
| `alexandria[].provider` | Identifier of the upstream data source handling the request. |

### Notes

- Requests require either `title_id` (prefixed with `tm` for movies, `ts` for shows, or `tss` for seasons) or a valid JustWatch `url`.
- `country` must be an ISO 3166-1 alpha-2 uppercase string (such as `US` or `DE`), and `language` must be an ISO 639-1 lowercase string (such as `en`).
- To view streaming availability across multiple countries simultaneously, query [justwatch/title-offers](/apis/justwatch/title-offers).
- To fetch individual episode breakdowns using a season ID from this response, use [justwatch/season-episodes](/apis/justwatch/season-episodes).
- Data comes from JustWatch and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/justwatch/title-detail.json`](../../../catalog/models/justwatch/title-detail.json) · Store page: https://www.sandbase.ai/model/justwatch/title-detail
