# ESPN Roster API: pricing, parameters and code examples

`espn/roster` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get athlete_id values and roster details for a team; feed athlete_id to `player`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/roster", "league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/roster', {'league': 'mens-college-basketball', 'sport': 'hockey', 'team_id': '30'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/roster", {
  "league": "mens-college-basketball",
  "sport": "hockey",
  "team_id": "30"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/roster", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "hockey",
	"team_id": "30",
})
```

Same call via the path form: `POST /v1/api/espn/roster` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Page size (default 100, max 200).  |
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `offset` | number |  | Zero-based offset into the full upstream list.  |
| `team_id` | string | yes | ESPN team id. Pattern: ^[0-9]+$.  |

## Details

This API retrieves a team's current roster, flattened into a single list of athletes along with team coaches and season metadata. It requires the sport slug, league slug, and numeric team ID, supporting pagination controls via offset and limit parameters.

### Use cases

- Look up active athlete IDs to query detailed player profiles using the player API.
- Display current team depth charts, jersey numbers, and assigned positions.
- Track injury designations and status updates across a team's active roster.
- Retrieve physical measurements, colleges, and experience levels for team roster analysis.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/roster" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `limit` | number | No | Page size (default 100, max 200). |
| `offset` | number | No | Zero-based offset into the full upstream list. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |
| `team_id` | string | Yes | ESPN team id. Pattern: ^[0-9]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b3218f234f25f390aea7c91469d047326e9cd8af72593166ce8e3bc3cc4016e8",
      "capability": "sports-data/roster",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "acBrwM9Ff4D",
      "feedbackToken": "v1.WyJiMzIxOGYyMzRmMjVmMzkwYWVhN2M5MTQ2OWQwNDczMjZlOWNkOGFmNzI1OTMxNjZjZThlM2JjM2NjNDAxNmU4IiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9yb3N0ZXIiLDE3OTcxNTA1NDRd.sul38...",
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
      "providerRequestId": "d5274bef-414c-4fe2-b801-b026defec3d4",
      "workflowRunId": "d5274bef-414c-4fe2-b801-b026defec3d4"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | List containing the execution results and response status for the roster request. |
| `alexandria[].capability` | The capability name executed for this request, formatted as sports-data/roster. |
| `alexandria[].error.code` | The error machine code, such as not_found when a team ID cannot be located. |
| `alexandria[].error.message` | A human-readable explanation of why the request failed. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 404. |
| `alexandria[].provider` | The data provider identifier handling the request, such as espn-com. |
| `alexandria[].providerRequestId` | Unique UUID tracking the downstream provider execution. |

### Notes

- Input requires matching `sport` and `league` slugs, which can be retrieved using [espn/leagues](/apis/espn/leagues).
- Pagination uses zero-based `offset` and supports a `limit` between 1 and 200 (defaults to 100).
- If an invalid or mismatched `team_id` is supplied, the API returns a 404 `not_found` error object.
- Extracted player IDs from a successful response can be passed directly to [espn/player](/apis/espn/player) for comprehensive profile details.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/roster.json`](../../../catalog/models/espn/roster.json) · Store page: https://www.sandbase.ai/model/espn/roster
