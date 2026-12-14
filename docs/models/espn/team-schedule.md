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

A team's season schedule from `site.api.espn.com/apis/site/v2/sports/{sport}/{league}/teams/{team_id}/schedule[?season=&seasontype=]`, as a bounded window (`offset`/`limit`, default 50) over the full list with `next_offset` continuation: every event with UTC start, status (including STATUS_POSTPONED), venue, competitors and final scores. Without `season` ESPN returns the current season. `season` is checked against ESPN's `requestedSeason` echo (the season the events belong to), not the top-level current season, so past seasons work (e.g. Manchester United 2024 = 2024-25); a season ESPN answers with a different season is `not_found`, and a non-current season carries a `not_current_season` warning naming ESPN's label (NHL/NBA seasons are labelled by their end year, so the 2026-27 NHL season is 2027). For soccer ESPN splits the season into completed results and upcoming fixtures (`fixture=true`); the program fetches both (fixtures only for the current or a future season, since ESPN's fixture list ignores `season`) and returns one chronological list, so a competition whose season has not started yet lists its fixtures instead of nothing. A soccer `league` is one competition; `league: "all"` (ESPN's All Competitions view) spans every competition the club or national team plays, with each event's competition in its `season.name`. An unknown team_id is `not_found`.

### When to use

List a team's fixtures and results with event_ids for `event`.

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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bye_week": null,
  "count": 3,
  "events": [
    {
      "attendance": 60098,
      "broadcasts": [
        "USA Net"
      ],
      "competitors": [
        {
          "abbreviation": "ARS",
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
          "uid": null,
          "url": "https://www.espn.com/soccer/club/_/id/359/arsenal",
          "winner": true
        }
      ],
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
  "limit": 3,
  "next_offset": 3,
  "observed_at_ms": 1790237125264,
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
    "record_summary": "4-0-1",
    "season_summary": "2026-27",
    "standing_summary": "2nd in English Premier League",
    "team_id": "359",
    "url": "https://www.espn.com/soccer/club/_/id/359/arsenal"
  },
  "total": 38
}
```

### Notes

- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/team-schedule.json`](../../../catalog/models/espn/team-schedule.json) · Store page: https://www.sandbase.ai/model/espn/team-schedule
