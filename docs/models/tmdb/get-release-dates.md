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

A movie's release dates by country from its TMDB releases page: ISO date, certification, release type (Premiere, Theatrical, Theatrical (limited), Digital, Physical, TV), language and note for every row, grouped as the page groups them.

### When to use

Is a film out yet, where and when it was or will be released, and with which rating.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/get-release-dates" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `tmdb_id` | number | No | TMDB movie id. |
| `url` | string | No | A themoviedb.org movie URL; alternative to tmdb_id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "media_type": "movie",
  "observed_at_ms": 1791923486171,
  "releases": [
    {
      "certification": "R",
      "country": "United States",
      "country_code": "US",
      "date": "2026-09-29",
      "language": null,
      "note": "AMC Lincoln Square 13 (New York City, New York)",
      "type": "Premiere"
    }
  ],
  "title": "Verity",
  "tmdb_id": 1283515,
  "total": 56,
  "url": "https://www.themoviedb.org/movie/1283515-verity/releases",
  "year": 2026
}
```

### Notes

- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/get-release-dates.json`](../../../catalog/models/tmdb/get-release-dates.json) · Store page: https://www.sandbase.ai/model/tmdb/get-release-dates
