# ESPN Team API: pricing, parameters and code examples

`espn/team` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read a team's record, standing and next fixture by team_id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/team", "league": "nfl", "sport": "football", "team_id": "2"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/team', {'league': 'nfl', 'sport': 'football', 'team_id': '2'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/team", {
  "league": "nfl",
  "sport": "football",
  "team_id": "2"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/team", sandbase.Params{
	"league": "nfl",
	"sport": "football",
	"team_id": "2",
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

The ESPN Team API returns profile data, standings summaries, segmented win-loss records, home venue details, and upcoming fixtures for a specific sports team. It requires the sport slug, league slug, and numerical ESPN team ID. Valid identifiers can be sourced using related discovery endpoints.

### Use cases

- Displaying a team's current division or conference standing summary alongside their overall win-loss record.
- Showing upcoming game details, including opponent, kickoff or tipoff time, and broadcast network.
- Rendering team identity assets such as primary hex colors, full names, and official logo URLs.
- Inspecting home and away split records alongside aggregated performance statistics.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/team" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "nfl", "sport": "football", "team_id": "2"}'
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
  "group": {
    "id": "4",
    "is_conference": false,
    "parent_id": "8"
  },
  "league": "nfl",
  "next_events": [
    {
      "attendance": 77957,
      "broadcasts": [
        "NBC"
      ],
      "competitors": [
        {
          "abbreviation": "GB",
          "athlete_id": null,
          "display_name": "Green Bay Packers",
          "form": null,
          "home_away": "home",
          "location": "Green Bay",
          "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/gb.png",
          "order": 0,
          "rank": null,
          "records": [
            {
              "name": null,
              "summary": "7-6",
              "type": "total"
            }
          ],
          "score": "37",
          "score_value": 37,
          "short_display_name": "Packers",
          "team_id": "9",
          "type": "team",
          "uid": null,
          "url": "https://www.espn.com/nfl/team/_/name/gb/green-bay-packers",
          "winner": false
        }
      ],
      "end_time": null,
      "event_id": "401873122",
      "name": "Buffalo Bills at Green Bay Packers",
      "neutral_site": false,
      "season": {
        "name": "2026",
        "type": 2,
        "year": 2026
      },
      "short_name": "BUF @ GB",
      "start_time": "2026-12-14T01:20Z",
      "status": {
        "category": "final",
        "clock": 0,
        "completed": true,
        "description": "Final",
        "detail": "Final",
        "display_clock": "0:00",
        "id": "3",
        "name": "STATUS_FINAL",
        "period": 4,
        "short_detail": "Final",
        "state": "post"
      },
      "time_valid": true,
      "uid": null,
      "url": "https://www.espn.com/nfl/game/_/gameId/401873122/bills-packers",
      "venue": {
        "city": "Green Bay",
        "country": "USA",
        "id": null,
        "indoor": null,
        "name": "Lambeau Field",
        "state": "WI"
      },
      "week": 14
    }
  ],
  "observed_at_ms": 1797262460085,
  "record": [
    {
      "description": null,
      "stats": [
        {
          "name": "OTLosses",
          "value": 0
        }
      ],
      "summary": "11-2",
      "type": "total"
    }
  ],
  "sport": "football",
  "standing_summary": "1st in AFC East",
  "team": {
    "abbreviation": "BUF",
    "color": "00338d",
    "display_name": "Buffalo Bills",
    "is_active": true,
    "location": "Buffalo",
    "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/buf.png",
    "name": "Bills",
    "nickname": "Bills",
    "short_display_name": "Bills",
    "slug": "buffalo-bills",
    "team_id": "2",
    "uid": "s:20~l:28~t:2",
    "url": "https://www.espn.com/nfl/team/_/name/buf/buffalo-bills"
  },
  "venue": {
    "city": "Orchard Park",
    "country": "USA",
    "id": "3883",
    "indoor": false,
    "name": "Highmark Stadium (Old)",
    "state": "NY"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `standing_summary` | Text summary of the team's current standing within their division or league, such as '1st in AFC East'. |
| `team.display_name` | Full display name of the team, combining location and mascot name. |
| `team.color` | The team's primary brand color represented as a six-character hex color code without the leading hash. |
| `record[].type` | The category of the record segment, such as 'total', 'home', or 'road'. |
| `record[].summary` | The win-loss record formatted as a string, typically in 'W-L' or 'W-L-T' format. |
| `record[].stats[].name` | The specific statistical metric name, such as 'wins', 'losses', 'ties', or 'avgPointsAgainst'. |
| `record[].stats[].value` | Numeric value for the corresponding record statistic. |
| `venue.name` | The designated home stadium or arena name for the team. |
| `next_events[].start_time` | ISO 8601 UTC timestamp indicating the scheduled start time of the upcoming event. |
| `next_events[].competitors[].score_value` | The numeric point total scored by the competitor in the scheduled or completed event. |

### Notes

- Valid `sport` and `league` slugs can be discovered using [espn/leagues](/apis/espn/leagues).
- Providing a nonexistent or invalid `team_id` returns a `not_found` error response.
- For the complete season fixture list beyond the next scheduled games, use [espn/team-schedule](/apis/espn/team-schedule).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/team.json`](../../../catalog/models/espn/team.json) · Store page: https://www.sandbase.ai/model/espn/team
