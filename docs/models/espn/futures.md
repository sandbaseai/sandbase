# ESPN Futures API: pricing, parameters and code examples

`espn/futures` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read current betting odds (American format) for a team or player to win a title, make the Final Four or playoffs, win a conference or an award, or list every futures market ESPN prices for a league season.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/futures", "league": "mens-college-basketball", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/futures', {'league': 'mens-college-basketball', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/futures", {
  "league": "mens-college-basketball",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/futures", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "hockey",
})
```

Same call via the path form: `POST /v1/api/espn/futures` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug: basketball, football (from `leagues`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug, e.g. mens-college-basketball, nba, nfl, college-football (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$.  |
| `season` | number |  | ESPN season year: the year the season ends for basketball (2026-27 = 2027), the calendar year for football (2026). Default: ESPN's current season for the league (one extra request to…  |
| `team_id` | string |  | Keep only books for this ESPN team id (e.g. USC 30) and the markets that have one. Pattern: ^[0-9]+$.  |
| `market_id` | string |  | Read one market by its id (from `markets[].market_id`, e.g. 232692 National Championship Winner). Unknown id: `not_found`. Pattern: ^[0-9]+$.  |
| `athlete_id` | string |  | Keep only books for this ESPN athlete id (award markets) and the markets that have one. Pattern: ^[0-9]+$.  |

## Details

ESPN's futures (bookmaker odds) markets for a league season from `sports.core.api.espn.com/v2/sports/{sport}/leagues/{league}/seasons/{season}/futures` (list) and `.../futures/{market_id}` (one market): championship winner, Final Four / playoff qualification, conference winners, player awards, each with the provider (DraftKings in every market observed) and one American-odds book per team or athlete. `season` defaults to ESPN's current season for the league. Optional `team_id` / `athlete_id` filters keep only that side's books and the markets that carry one (`not_found` when none does); `market_id` reads one market. The market set is the bookmaker's and changes through the season; ESPN lists no 'make the NCAA tournament' market, so title / Final Four / conference odds are the closest priced signals for men's college basketball.

### When to use

Read current betting odds (American format) for a team or player to win a title, make the Final Four or playoffs, win a conference or an award, or list every futures market ESPN prices for a league season.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/futures" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "hockey"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `athlete_id` | string | No | Keep only books for this ESPN athlete id (award markets) and the markets that have one. Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN league slug, e.g. mens-college-basketball, nba, nfl, college-football (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `market_id` | string | No | Read one market by its id (from `markets[].market_id`, e.g. 232692 National Championship Winner). Unknown id: `not_found`. Pattern: ^[0-9]+$. |
| `season` | number | No | ESPN season year: the year the season ends for basketball (2026-27 = 2027), the calendar year for football (2026). Default: ESPN's current season for the league (one extra request to `sports.core.api.espn.com/v2/sports/{sport}/leagues/{league}`). |
| `sport` | string | Yes | ESPN sport slug: basketball, football (from `leagues`). Pattern: ^[a-z][a-z0-9-]*$. |
| `team_id` | string | No | Keep only books for this ESPN team id (e.g. USC 30) and the markets that have one. Pattern: ^[0-9]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "a7aa2c8a622a9f5a29c04379ce889c4b1428ab7d09da0b49410f553776b08d10",
      "capability": "sports-data/futures",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "aKg176hk1Hr",
      "feedbackToken": "v1.WyJhN2FhMmM4YTYyMmE5ZjVhMjljMDQzNzljZTg4OWM0YjE0MjhhYjdkMDlkYTBiNDk0MTBmNTUzNzc2YjA4ZDEwIiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9mdXR1cmVzIiwxNzk3MTUwNTQxXQ.Vz8...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "espn-com",
      "providerRequestId": "8e783c8a-21cb-4dc8-94b9-f536d116f84f",
      "workflowRunId": "8e783c8a-21cb-4dc8-94b9-f536d116f84f"
    }
  ],
  "creditsCost": 0
}
```

### Notes

- Data comes from ESPN through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/futures.json`](../../../catalog/models/espn/futures.json) · Store page: https://www.sandbase.ai/model/espn/futures
