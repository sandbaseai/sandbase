# ESPN Team Schedule API: pricing, parameters and code examples

`espn/team-schedule` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

List a team's fixtures and results with event_ids for `event`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/team-schedule", "league": "eng.1", "sport": "soccer", "team_id": "359"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/team-schedule', {'league': 'eng.1', 'sport': 'soccer', 'team_id': '359'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/team-schedule", {
  "league": "eng.1",
  "sport": "soccer",
  "team_id": "359"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/team-schedule", sandbase.Params{
	"league": "eng.1",
	"sport": "soccer",
	"team_id": "359",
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

Returns a team's full season schedule, including upcoming fixtures and completed match results with final scores, event statuses, and venues. It requires a valid sport slug, league slug, and numeric team ID. Optional parameters allow querying historical seasons, specific season phases, and paginating through events.

### Use cases

- Display a team's complete season fixture list and past match outcomes on a team dashboard.
- Retrieve event IDs to fetch detailed game data from downstream match endpoints.
- Track home and away schedules, attendance figures, and venue locations across a season.
- Review past season results for clubs or national teams across single or multiple competitions.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/team-schedule" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "eng.1", "sport": "soccer", "team_id": "359"}'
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
  "bye_week": null,
  "count": 38,
  "events": [
    {
      "attendance": 60098,
      "broadcasts": [
        "USA Net"
      ],
      "competitors": [
        {
          "abbreviation": "ARS",
          "athlete_id": null,
          "display_name": "Arsenal",
          "form": null,
          "home_away": "home",
          "location": "Arsenal",
          "logo": "https://a.espncdn.com/i/teamlogos/soccer/500/359.png",
          "order": 0,
          "rank": null,
          "records": [
            {
              "name": null,
              "summary": "1-0-0",
              "type": "total"
            }
          ],
          "score": "3",
          "score_value": 3,
          "short_display_name": "Arsenal",
          "team_id": "359",
          "type": "team",
          "uid": null,
          "url": "https://www.espn.com/soccer/club/_/id/359/arsenal",
          "winner": true
        }
      ],
      "end_time": null,
      "event_id": "401879301",
      "name": "Coventry City at Arsenal",
      "neutral_site": false,
      "season": {
        "name": "2026-27 English Premier League",
        "type": 14308,
        "year": 2026
      },
      "short_name": "COV @ ARS",
      "start_time": "2026-08-21T19:00Z",
      "status": {
        "category": "final",
        "clock": 5400,
        "completed": true,
        "description": "Full Time",
        "detail": "FT",
        "display_clock": "90'+5'",
        "id": "28",
        "name": "STATUS_FULL_TIME",
        "period": 2,
        "short_detail": "FT",
        "state": "post"
      },
      "time_valid": true,
      "uid": null,
      "url": "https://www.espn.com/soccer/match/_/gameId/401879301/coventry-city-arsenal",
      "venue": {
        "city": "London",
        "country": "England",
        "id": null,
        "indoor": null,
        "name": "Emirates Stadium",
        "state": null
      },
      "week": null
    }
  ],
  "league": "eng.1",
  "limit": 50,
  "next_offset": null,
  "observed_at_ms": 1797262462747,
  "offset": 0,
  "requested_season": {
    "name": "2026-27 English Premier League",
    "type": 14308,
    "year": 2026
  },
  "season": {
    "name": "2026-27 English Premier League",
    "type": 14308,
    "year": 2026
  },
  "sport": "soccer",
  "team": {
    "abbreviation": "ARS",
    "display_name": "Arsenal",
    "location": "Arsenal",
    "logo": "https://a.espncdn.com/i/teamlogos/soccer/500/359.png",
    "name": "Arsenal",
    "record_summary": "10-4-1",
    "season_summary": "2026-27",
    "standing_summary": "1st in English Premier League",
    "team_id": "359",
    "url": "https://www.espn.com/soccer/club/_/id/359/arsenal"
  },
  "total": 38
}
```

### Response fields

| Field | Meaning |
|---|---|
| `count` | The number of events returned in the current response window. |
| `total` | Total count of scheduled events available for the requested team and season. |
| `events[].event_id` | Unique identifier for the scheduled event, used to query game details. |
| `events[].start_time` | Event kickoff or start time formatted as an ISO 8601 UTC timestamp. |
| `events[].status.name` | Machine-readable match status code, such as STATUS_FULL_TIME or STATUS_POSTPONED. |
| `events[].competitors[].score` | Final score recorded for the competitor as a string, or null if the match is unplayed. |
| `events[].competitors[].winner` | Boolean flag indicating whether the competitor won the event. |
| `events[].venue.name` | Name of the stadium or arena hosting the event. |
| `team.record_summary` | Overall win-draw-loss or win-loss record summary for the team in the requested season. |
| `next_offset` | Offset value for retrieving the next page of results, or null if no further events remain. |

### Notes

- Use the returned `events[].event_id` values to query single-match details via [ESPN Event](/apis/espn/event) or team rosters via [ESPN Roster](/apis/espn/roster).
- Results support pagination using zero-based `offset` and `limit` (default 50, maximum 200), continuing with `next_offset`.
- Season labeling depends on the sport: soccer and the NFL use the start year (e.g., 2025 for 2025-26), while multi-year US leagues like the NBA and NHL use the concluding year (e.g., 2027 for 2026-27).
- Setting `league` to 'all' for soccer combines all domestic and international competitions the team participates in into a single chronological list.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/team-schedule.json`](../../../catalog/models/espn/team-schedule.json) · Store page: https://www.sandbase.ai/model/espn/team-schedule
