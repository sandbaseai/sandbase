# TMDB Get Credits API: pricing, parameters and code examples

`tmdb/get-credits` · data API · TMDB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Who is in a film or show and who made it, beyond the top-billed strip get_title returns.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tmdb/get-credits"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tmdb/get-credits', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tmdb/get-credits", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tmdb/get-credits", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/tmdb/get-credits` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | A themoviedb.org movie or TV URL; alternative to media_type + tmdb_id.  |
| `tmdb_id` | number |  | Tmdb id.  |
| `media_type` | string |  | Media type.  |

## Details

The full cast and crew of a movie or TV show from its TMDB cast page: every cast member with character (and episode count for TV), every crew member with department and job(s), plus the counts the page shows.

### When to use

Who is in a film or show and who made it, beyond the top-billed strip get_title returns.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/get-credits" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `media_type` | string | No | Media type. |
| `tmdb_id` | number | No | Tmdb id. |
| `url` | string | No | A themoviedb.org movie or TV URL; alternative to media_type + tmdb_id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "cast": [
    {
      "character": "Cal Trask",
      "name": "James Dean",
      "order": 0,
      "person_id": 2749,
      "url": "https://www.themoviedb.org/person/2749-james-dean"
    }
  ],
  "cast_count": 82,
  "crew": [
    {
      "department": "Art",
      "jobs": [
        "Production Design"
      ],
      "name": "James Basevi",
      "person_id": 2763,
      "url": "https://www.themoviedb.org/person/2763-james-basevi"
    }
  ],
  "crew_count": 28,
  "media_type": "movie",
  "observed_at_ms": 1791923467085,
  "title": "East of Eden",
  "tmdb_id": 220,
  "url": "https://www.themoviedb.org/movie/220-east-of-eden/cast",
  "year": 1955
}
```

### Notes

- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/get-credits.json`](../../../catalog/models/tmdb/get-credits.json) · Store page: https://www.sandbase.ai/model/tmdb/get-credits
