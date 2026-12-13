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

One football (soccer) player's statistics for one competition and season from ESPN's core API (`sports.core.api.espn.com/v2/sports/soccer/leagues/{league}[/seasons/{season}]/athletes/{athlete_id}` and the statistics it points to): ESPN's categories (general, offensive, defensive, goalKeeping) with each stat's name, display name, abbreviation, value and display value, 95 to 106 in all: appearances, starts, minutes, goals, assists, shots and shots on target, passes, tackles, fouls, yellow and red cards, saves, clean sheets, goals conceded and more. Also the athlete's name, position and club (team_id) that season. Without `season` ESPN's current season. ESPN sends wins, draws, losses, winPct and the four average ratings as 0 for every player observed; for a player with appearances those values are null with a `note` instead of a false 0. An athlete ESPN does not know, or a league or season without a statistics line for the player (Harry Kane in eng.1 or in the 2010 Bundesliga), is `not_found`; a sport other than soccer is `invalid_input`. The bio is `player`.

### When to use

Read a football (soccer) player's season line in one competition (appearances, minutes, goals, assists, shots, cards, saves), e.g. Harry Kane in the 2025-26 Bundesliga; find athlete_id with `leaders`, `roster`, `search` or event key plays.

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

### Notes

- Data comes from ESPN through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/player-season-stats.json`](../../../catalog/models/espn/player-season-stats.json) · Store page: https://www.sandbase.ai/model/espn/player-season-stats
