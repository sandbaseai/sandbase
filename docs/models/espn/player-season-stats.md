# ESPN Player Season Stats API: pricing, parameters and code examples

`espn/player-season-stats` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read a football (soccer) player's season line in one competition (appearances, minutes, goals, assists, shots, cards, saves), e.g.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/player-season-stats", "athlete_id": "5080172", "league": "mens-college-basketball"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/player-season-stats', {'athlete_id': '5080172', 'league': 'mens-college-basketball'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/player-season-stats", {
  "athlete_id": "5080172",
  "league": "mens-college-basketball"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/player-season-stats", sandbase.Params{
	"athlete_id": "5080172",
	"league": "mens-college-basketball",
})
```

Same call via the path form: `POST /v1/api/espn/player-season-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string |  | Only `soccer` (football): ESPN's statistics feed this reads differs for other sports. Optional.  |
| `league` | string | yes | ESPN football (soccer) league slug: eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1,…  |
| `season` | number |  | Season start year (2025 = 2025-26). Default: ESPN's current season.  |
| `athlete_id` | string | yes | ESPN athlete id (from leaders / roster / search / event key plays). Pattern: ^[0-9]+$.  |

## Details

This API retrieves a football (soccer) player's detailed seasonal statistics line for a specific competition, including general, offensive, defensive, and goalkeeping metrics. It requires an athlete identifier and a league slug, with an optional season year parameter. When no season is supplied, it defaults to the competition's current season.

### Use cases

- Look up Harry Kane's goal and assist totals in the Bundesliga for the current campaign.
- Retrieve goalkeeping metrics like saves and clean sheets for a goalkeeper in the UEFA Champions League.
- Evaluate defensive metrics such as tackles and fouls committed by a midfielder in Premier League matches.
- Verify appearances, minutes played, and disciplinary cards accumulated by a player across a domestic league season.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/player-season-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"athlete_id": "5080172", "league": "mens-college-basketball"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `athlete_id` | string | Yes | ESPN athlete id (from leaders / roster / search / event key plays). Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN football (soccer) league slug: eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1, usa.1 MLS, mex.1, uefa.champions, uefa.europa, uefa.europa.conf (from `leagues` with sport soccer). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `season` | number | No | Season start year (2025 = 2025-26). Default: ESPN's current season. |
| `sport` | string | No | Only `soccer` (football): ESPN's statistics feed this reads differs for other sports. Optional. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "41ec2bb87a54d6b8f2545fe77749935349676c0d2390414b8994a11a517ec5ef",
      "capability": "sports-data/player_season_stats",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "aY8X5FyqJJd",
      "feedbackToken": "v1.WyI0MWVjMmJiODdhNTRkNmI4ZjI1NDVmZTc3NzQ5OTM1MzQ5Njc2YzBkMjM5MDQxNGI4OTk0YTExYTUxN2VjNWVmIiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9wbGF5ZXJfc2Vhc29uX3N0YXRzIiwxNz...",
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
      "providerRequestId": "7f298411-b24e-4c14-8dce-b580acf53551",
      "workflowRunId": "7f298411-b24e-4c14-8dce-b580acf53551"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[]` | The list of response payloads and operational metadata returned for the query. |
| `alexandria[].alexandriaId` | The unique hash identifying this specific data execution. |
| `alexandria[].capability` | The capability name of the requested endpoint, such as sports-data/player_season_stats. |
| `alexandria[].error` | An error object containing error details if the player, league, or season record is missing. |
| `alexandria[].error.code` | The machine-readable error string, such as not_found. |
| `alexandria[].error.message` | A human-readable explanation of why the request could not be fulfilled. |
| `alexandria[].error.status` | The HTTP status code associated with the error condition, such as 404. |
| `alexandria[].provider` | The source service provider supplying the underlying sports data. |
| `alexandria[].workflowRunId` | The identifier of the workflow execution run for tracking purposes. |

### Notes

- The endpoint only supports soccer; passing any other sport results in an invalid_input error.
- Athlete IDs can be discovered via endpoints such as [espn/roster](/apis/espn/roster), [espn/leaders](/apis/espn/leaders), or match event key plays, while general biographical profiles are available in [espn/player](/apis/espn/player).
- If a player has no recorded stats for the specified league and season combination, the API returns a not_found error.
- ESPN reports wins, draws, losses, win percentage, and average ratings as 0 for all players; for players with appearances, these fields are returned as null accompanied by an explanatory note.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/player-season-stats.json`](../../../catalog/models/espn/player-season-stats.json) · Store page: https://www.sandbase.ai/model/espn/player-season-stats
