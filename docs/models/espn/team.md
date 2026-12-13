# ESPN Team API: pricing, parameters and code examples

`espn/team` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read a team's record, standing and next fixture by team_id.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/team", "league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/team', {'league': 'mens-college-basketball', 'sport': 'hockey', 'team_id': '30'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/team", {
  "league": "mens-college-basketball",
  "sport": "hockey",
  "team_id": "30"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/team", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "hockey",
	"team_id": "30",
})
```

Same call via the path form: `POST /v1/api/espn/team` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `team_id` | string | yes | ESPN team id (from teams / scoreboard competitors / search). Pattern: ^[0-9]+$.  |

## Details

Returns profile and season metadata for a single sports team, including standing summaries, records, group IDs, venue information, and upcoming fixtures. It requires the sport slug, league slug, and numeric team ID. If the specified team ID does not exist in the requested sport and league combination, the endpoint returns a not-found error.

### Use cases

- Displaying current league standings and divisional ranking summaries on a team profile page.
- Checking a team's upcoming scheduled fixture to highlight next match details.
- Retrieving home venue details and group affiliations for specific sports franchises.
- Showing season win-loss records and stat lines for a selected team.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/team" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |
| `team_id` | string | Yes | ESPN team id (from teams / scoreboard competitors / search). Pattern: ^[0-9]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "914d3b6cb56c094da058d6506e30aa3517f6d3ac6ae78e37d78ea737225559b9",
      "capability": "sports-data/team",
      "error": {
        "code": "not_found",
        "message": "ESPN has no team 30 in hockey/mens-college-basketball",
        "status": 404
      },
      "feedbackRef": "apHL_-3OMOC",
      "feedbackToken": "v1.WyI5MTRkM2I2Y2I1NmMwOTRkYTA1OGQ2NTA2ZTMwYWEzNTE3ZjZkM2FjNmFlNzhlMzdkNzhlYTczNzIyNTU1OWI5IiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS90ZWFtIiwxNzk3MTUwNTQ0XQ.5DtWh_C...",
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
      "providerRequestId": "cedcbdc6-3eaa-43b3-8d46-666d0ffd7155",
      "workflowRunId": "cedcbdc6-3eaa-43b3-8d46-666d0ffd7155"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].capability` | The internal capability identifier assigned to this query, such as 'sports-data/team'. |
| `alexandria[].error.code` | A machine-readable string code indicating the error state, such as 'not_found'. |
| `alexandria[].error.message` | A human-readable description explaining why the request failed. |
| `alexandria[].error.status` | The standard HTTP status code corresponding to the result, such as 404. |
| `alexandria[].provider` | The origin data provider tag associated with the response. |
| `alexandria[].providerRequestId` | The unique UUID generated to track this individual request. |

### Notes

- The 'sport' and 'league' parameters require valid slug combinations, which can be verified using [espn/leagues](/apis/espn/leagues).
- Team IDs must be purely numeric strings matching the pattern '^[0-9]+$'.
- Invalid or mismatched team, league, and sport combinations return an error object with status 404 and code 'not_found'.
- To view a team's full calendar of past and upcoming matchups, use [espn/team-schedule](/apis/espn/team-schedule).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/team.json`](../../../catalog/models/espn/team.json) · Store page: https://www.sandbase.ai/model/espn/team
