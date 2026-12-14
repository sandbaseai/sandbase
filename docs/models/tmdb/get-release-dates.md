# TMDB Get Release Dates API: pricing, parameters and code examples

`tmdb/get-release-dates` · data API · TMDB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Is a film out yet, where and when it was or will be released, and with which rating.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tmdb/get-release-dates"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tmdb/get-release-dates', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tmdb/get-release-dates", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tmdb/get-release-dates", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/tmdb/get-release-dates` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A themoviedb.org movie URL; alternative to tmdb_id.  |
| `tmdb_id` | number |  | TMDB movie id.  |

## Details

This API retrieves movie release dates, distribution types, and country-specific content ratings from TMDB. It requires either a numeric TMDB movie identifier (`tmdb_id`) or a full TMDB movie release URL (`url`).

### Use cases

- Checking whether a movie has launched in theaters or digitally in a specific country.
- Auditing regional age certifications and rating classifications across global territories.
- Tracking physical media release dates, such as DVD and Blu-ray availability.
- Cataloging premiere and film festival screening dates before a wider commercial release.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/get-release-dates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"url": "https://www.themoviedb.org/movie/27205"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tmdb_id` | number | No | TMDB movie id. |
| `url` | string | No | A themoviedb.org movie URL; alternative to tmdb_id. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "media_type": "movie",
  "observed_at_ms": 1797263136891,
  "releases": [
    {
      "certification": null,
      "country": "United States",
      "country_code": "US",
      "date": "2010-07-13",
      "language": null,
      "note": "Hollywood, California",
      "type": "Premiere"
    }
  ],
  "title": "Inception",
  "tmdb_id": 27205,
  "total": 113,
  "url": "https://www.themoviedb.org/movie/27205-inception/releases",
  "year": 2010
}
```

### Response fields

| Field | Meaning |
|---|---|
| `releases[].date` | Release date in ISO 8601 calendar format (YYYY-MM-DD). |
| `releases[].country_code` | Two-letter ISO country code representing the release territory. |
| `releases[].type` | Distribution medium or release category, such as Premiere, Theatrical, Physical, or Digital. |
| `releases[].certification` | Content rating or age classification issued in that country, or null if unrated. |
| `releases[].note` | Additional contextual details regarding the release, such as screening venue or disc format. |
| `total` | Total number of recorded release events across all countries. |
| `observed_at_ms` | Unix timestamp in milliseconds representing when the data was retrieved. |
| `tmdb_id` | Unique integer identifier for the movie on TMDB. |

### Notes

- Requests accept either `tmdb_id` or `url`; only one parameter is needed to fetch release information.
- Fields such as `certification`, `language`, and `note` may return `null` when not documented.
- If you only have a title or want broader movie details before querying releases, use [tmdb/search](/apis/tmdb/search) or [tmdb/get-title](/apis/tmdb/get-title).
- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/get-release-dates.json`](../../../catalog/models/tmdb/get-release-dates.json) · Store page: https://www.sandbase.ai/model/tmdb/get-release-dates
