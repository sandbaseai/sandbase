# TMDB Get Season API: pricing, parameters and code examples

`tmdb/get-season` · data API · TMDB · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Episode list and air dates of a season; is a new episode out yet.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "tmdb/get-season", "season_number": 10, "tmdb_id": 10}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('tmdb/get-season', {'season_number': 10, 'tmdb_id': 10})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("tmdb/get-season", {
  "season_number": 10,
  "tmdb_id": 10
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "tmdb/get-season", sandbase.Params{
	"season_number": 10,
	"tmdb_id": 10,
})
```

Same call via the path form: `POST /v1/api/tmdb/get-season` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `tmdb_id` | number | yes | TMDB TV show id.  |
| `season_number` | number | yes | Season number as TMDB numbers it (0 = specials).  |

## Details

One season of a TV show from its TMDB season page: season name and year plus every episode with number, name, air date, runtime, user score percentage and overview.

### When to use

Episode list and air dates of a season; is a new episode out yet.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/tmdb/get-season" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"season_number": 10, "tmdb_id": 10}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `season_number` | number | Yes | Season number as TMDB numbers it (0 = specials). |
| `tmdb_id` | number | Yes | TMDB TV show id. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "episode_count": 7,
  "episodes": [
    {
      "air_date": "2026-10-01",
      "episode_number": 1,
      "name": "Brothers",
      "overview": "Torn apart by a domineering father, brothers Adam and Charles Trask are forced into opposing paths to adulthood — one far away, one close to home.",
      "runtime_minutes": 51,
      "url": "https://www.themoviedb.org/tv/258165-east-of-eden/season/1/episode/1",
      "user_score_percent": 81
    }
  ],
  "name": "Limited Series",
  "observed_at_ms": 1791923503427,
  "season_number": 1,
  "tmdb_id": 258165,
  "url": "https://www.themoviedb.org/tv/258165-east-of-eden/season/1",
  "year": 2026
}
```

### Notes

- Data comes from TMDB and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/tmdb/get-season.json`](../../../catalog/models/tmdb/get-season.json) · Store page: https://www.sandbase.ai/model/tmdb/get-season
