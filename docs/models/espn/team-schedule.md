# ESPN Team Schedule API: pricing, parameters and code examples

`espn/team-schedule` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

List a team's fixtures and results with event_ids for `event`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/team-schedule", "league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/team-schedule', {'league': 'mens-college-basketball', 'sport': 'hockey', 'team_id': '30'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/team-schedule", {
  "league": "mens-college-basketball",
  "sport": "hockey",
  "team_id": "30"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/team-schedule", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "hockey",
	"team_id": "30",
})
```

Same call via the path form: `POST /v1/api/espn/team-schedule` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Page size (default 50, max 200).  |
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `offset` | number |  | Zero-based offset into the full upstream list.  |
| `season` | number |  | ESPN season year, as ESPN labels it: the start year for soccer and the NFL (2025 = 2025-26 Premier League, 2026 = 2026 NFL season), the end year for US leagues spanning two calendar years such as the NHL and NBA (2027…  |
| `team_id` | string | yes | ESPN team id. Pattern: ^[0-9]+$.  |
| `seasontype` | number |  | 1 preseason, 2 regular season (ESPN's default for US leagues), 3 postseason.  |

## Details

Returns a team's chronological schedule of events, fixtures, and final results across a specific season. It requires a sport slug, a league slug, and a numerical team ID, with optional filtering for season year and season type. The response includes UTC event start times, venues, competitors, scores, and status updates.

### Use cases

- Retrieve all upcoming match fixtures and event IDs to feed into the [espn/event](/apis/espn/event) endpoint.
- Display a club's completed match history and final scores for a past or current league season.
- Show a multi-competition calendar for soccer clubs by querying with the league set to all.
- Track schedule adjustments and postponed games for a specific team throughout the season.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/team-schedule" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `limit` | number | No | Page size (default 50, max 200). |
| `offset` | number | No | Zero-based offset into the full upstream list. |
| `season` | number | No | ESPN season year, as ESPN labels it: the start year for soccer and the NFL (2025 = 2025-26 Premier League, 2026 = 2026 NFL season), the end year for US leagues spanning two calendar years such as the NHL and NBA (2027 = 2026-27). Omit for the current season. Past seasons are supported. |
| `seasontype` | number | No | 1 preseason, 2 regular season (ESPN's default for US leagues), 3 postseason. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |
| `team_id` | string | Yes | ESPN team id. Pattern: ^[0-9]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "c4423619392f780d707414aeeca16ee27b4d7548d6b5da7d1e4b41d16f1e1fcc",
      "capability": "sports-data/team_schedule",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "a38EbZfrD0A",
      "feedbackToken": "v1.WyJjNDQyMzYxOTM5MmY3ODBkNzA3NDE0YWVlY2ExNmVlMjdiNGQ3NTQ4ZDZiNWRhN2QxZTRiNDFkMTZmMWUxZmNjIiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS90ZWFtX3NjaGVkdWxlIiwxNzk3MTUwNT...",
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
      "providerRequestId": "edbdacfb-32b9-49bd-a481-4d59d41c73b1",
      "workflowRunId": "edbdacfb-32b9-49bd-a481-4d59d41c73b1"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria` | The list of execution response objects returned for the queried capability. |
| `alexandria[].alexandriaId` | Unique hex-encoded tracking identifier for the execution record. |
| `alexandria[].capability` | The specific capability name invoked, here set to sports-data/team_schedule. |
| `alexandria[].error.code` | Standard error code string indicating the outcome, such as not_found. |
| `alexandria[].error.message` | Human-readable description of why the schedule request failed or could not be located. |
| `alexandria[].error.status` | HTTP status code representing the error state, such as 404. |
| `alexandria[].provider` | The data provider slug that handled the upstream schedule request. |
| `alexandria[].providerRequestId` | UUID identifier assigned by the provider to trace the external schedule query. |

### Notes

- Season labeling depends on the sport: soccer and the NFL use the start year (e.g., 2025 for 2025-26), while the NBA and NHL use the ending year (e.g., 2027 for 2026-27).
- Pagination is controlled using the zero-based offset and limit parameters, with a default page size of 50 and a maximum of 200.
- Setting league to all for soccer aggregates matches across all domestic and continental tournaments for the team.
- Use [espn/team](/apis/espn/team) to resolve valid team IDs, or [espn/leagues](/apis/espn/leagues) to look up valid sport and league slug pairings.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/team-schedule.json`](../../../catalog/models/espn/team-schedule.json) · Store page: https://www.sandbase.ai/model/espn/team-schedule
