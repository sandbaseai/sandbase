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

This API returns futures betting odds for league championships, conference titles, playoff qualification, and individual player awards in American odds format. It requires a sport slug and a league slug, with optional parameters to target a specific season, market, team, or athlete. When entities or markets do not match or carry no active books, the API returns a not found response.

### Use cases

- Retrieve current American-style championship and conference title odds across an entire league.
- Look up player award betting markets such as MVP or Player of the Year using athlete IDs.
- Filter active title and Final Four qualification odds for a specific team using its ESPN team ID.
- Query detailed odds and bookmaker entries for an individual market using its market ID.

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

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex string identifying the query execution result. |
| `alexandria[].capability` | The capability name invoked to service the futures lookup. |
| `alexandria[].error.code` | Machine-readable error identifier indicating failure, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable description explaining why the data was not found or failed. |
| `alexandria[].error.status` | HTTP status code representing the outcome of the query, such as 404. |
| `alexandria[].provider` | The source platform identifier handling the underlying data resolution. |
| `alexandria[].workflowRunId` | Identifier tracking the execution run of the workflow request. |

### Notes

- The 'season' parameter represents the completion year for basketball (e.g., 2027 for the 2026-27 season) or the calendar year for football; leaving it blank defaults to the current league season.
- Mismatched parameters (such as pairing hockey sport with mens-college-basketball league) or nonexistent market IDs result in a 404 'not_found' error.
- Sport and league slugs can be looked up using [espn/leagues](/apis/espn/leagues), and team identifiers can be confirmed using [espn/team](/apis/espn/team).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/futures.json`](../../../catalog/models/espn/futures.json) · Store page: https://www.sandbase.ai/model/espn/futures
