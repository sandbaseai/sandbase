# ESPN Boxscore API: pricing, parameters and code examples

`espn/boxscore` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get player-level box score stats for a game (shots on goal, passing/rushing/receiving yards, points, rebounds, strikeouts, saves) to audit props or bets, plus per-period scoring; find the event_id with scoreboard or…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/boxscore", "event_id": "401892533", "league": "mens-college-basketball", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/boxscore', {'event_id': '401892533', 'league': 'mens-college-basketball', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/boxscore", {
  "event_id": "401892533",
  "league": "mens-college-basketball",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/boxscore", sandbase.Params{
	"event_id": "401892533",
	"league": "mens-college-basketball",
	"sport": "hockey",
})
```

Same call via the path form: `POST /v1/api/espn/boxscore` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug, e.g. football, hockey, basketball, baseball, soccer (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, nhl, nba, mlb, wnba, college-football; football (soccer): eng.1, ger.1, ger.2, ger.dfb_pokal, aut.1, esp.1, ita.1, fra.1, ned.1, usa.1, usa.nwsl, uefa.champions (from…  |
| `event_id` | string | yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$.  |

## Details

Player box score (player stats, props auditing) for one game from ESPN's `site.api.espn.com/apis/site/v2/sports/{sport}/{league}/summary?event=`: the event card (status, final score), per-team per-period linescores, and every player's stat line grouped by ESPN's categories with ESPN's stat keys, labels and descriptions preserved: NFL passing/rushing/receiving/defensive/kicking/punting/returns, NHL forwards/defense and goalies (shots on goal = key `shotsTotal`, time on ice, saves, save percentage), NBA points/rebounds/assists/minutes, MLB batting and pitching, football (soccer) match rosters including goalkeepers (saves, goals conceded), each team with ESPN's `formation` (e.g. 4-2-3-1) when it sends one. Categories are read generically, so any league ESPN gives a box score for works. Since 1.3.1 a category with no `name` or `type` is kept and named from `label`, `displayName`, or its first stat key (an NBA or college basketball table has none of those and is named `minutes`). A player row whose `stats` length differs from `keys` is kept: missing cells are null, extra cells are dropped, and `note` names the rows. `upstream_schema_changed` is reserved for a payload that cannot be read. Also the per-team game leaders (e.g. passing/rushing/receiving yards, goals/assists/points). A scheduled game has no player lines (`teams: []` with a `note`); when ESPN reports every player stat as 0 for a match with a non-zero score (some women's soccer competitions) the lines are null with a `note` rather than zeros. An unknown event, or an event of another league, is `not_found`.

### When to use

Get player-level box score stats for a game (shots on goal, passing/rushing/receiving yards, points, rebounds, strikeouts, saves) to audit props or bets, plus per-period scoring; find the event_id with scoreboard or team_schedule.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/boxscore" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": "401892533", "league": "mens-college-basketball", "sport": "hockey"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | string | Yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, nhl, nba, mlb, wnba, college-football; football (soccer): eng.1, ger.1, ger.2, ger.dfb_pokal, aut.1, esp.1, ita.1, fra.1, ned.1, usa.1, usa.nwsl, uefa.champions (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, hockey, basketball, baseball, soccer (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "event": {
    "attendance": null,
    "broadcasts": [
      "ESPN+"
    ],
    "competitors": [
      {
        "abbreviation": "MIN",
        "athlete_id": null,
        "display_name": "Minnesota Wild",
        "form": null,
        "home_away": "home",
        "location": "Minnesota",
        "logo": "https://a.espncdn.com/i/teamlogos/nhl/500/min.png",
        "order": 0,
        "rank": null,
        "records": [
          {
            "name": null,
            "summary": "6-2-1",
            "type": "total"
          }
        ],
        "score": "2",
        "score_value": 2,
        "short_display_name": null,
        "team_id": "30",
        "type": null,
        "uid": "s:70~l:90~t:30",
        "url": "https://www.espn.com/nhl/team/_/name/min/minnesota-wild",
        "winner": true
      }
    ],
    "end_time": null,
    "event_id": "401892533",
    "name": null,
    "neutral_site": false,
    "season": {
      "name": null,
      "type": 2,
      "year": 2027
    },
    "short_name": null,
    "start_time": "2026-10-18T22:00Z",
    "status": {
      "category": "final",
      "clock": null,
      "completed": true,
      "description": "Final",
      "detail": "Final",
      "display_clock": null,
      "id": "3",
      "name": "STATUS_FINAL",
      "period": null,
      "short_detail": "Final",
      "state": "post"
    },
    "time_valid": true,
    "uid": "s:70~l:90~e:401892533",
    "url": "https://www.espn.com/nhl/game/_/gameId/401892533/blue-jackets-wild",
    "venue": null,
    "week": null
  },
  "last_updated": "2026-10-19T00:27:55Z",
  "leaders": [
    {
      "abbreviation": "MIN",
      "categories": [
        {
          "display_name": "Goals",
          "leaders": [
            {
              "athlete_id": "5080172",
              "display_name": "Danila Yurov",
              "display_value": "1",
              "summary": null,
              "value": 1
            }
          ],
          "name": "goals"
        }
      ],
      "display_name": "Minnesota Wild",
      "team_id": "30"
    }
  ],
  "league": {
    "abbreviation": "NHL",
    "id": "90",
    "name": "National Hockey League",
    "season": null,
    "slug": "nhl",
    "uid": "s:70~l:90"
  },
  "linescores": [
    {
      "abbreviation": "MIN",
      "display_name": "Minnesota Wild",
      "home_away": "home",
      "periods": [
        {
          "display_value": "1",
          "period": 1,
          "value": 1
        }
      ],
      "score": "2",
      "team_id": "30"
    }
  ],
  "note": null,
  "observed_at_ms": 1792444867904,
  "player_stats_available": true,
  "sport": "hockey",
  "teams": [
    {
      "abbreviation": "CBJ",
      "categories": [
        {
          "athletes": [
            {
              "active": null,
              "athlete_id": "2555315",
              "did_not_play": null,
              "display_name": "Charlie Coyle",
              "ejected": null,
              "jersey": "3",
              "position": "C",
              "reason": null,
              "short_name": "C. Coyle",
              "starter": null,
              "stats": {
                "assists": "0",
                "blockedShots": "2",
                "evenStrengthTimeOnIce": "15:23",
                "faceoffPercent": "43.8",
                "faceoffsLost": "9",
                "faceoffsWon": "7",
                "giveaways": "2",
                "goals": "0",
                "hits": "0",
                "penalties": "1",
                "penaltyMinutes": "2",
                "plusMinus": "0",
                "powerPlayTimeOnIce": "3:10",
                "shifts": "21",
                "shootoutGoals": "0",
                "shortHandedTimeOnIce": "1:08",
                "shotsMissed": "1",
                "shotsTotal": "2",
                "takeaways": "1",
                "timeOnIce": "19:41",
                "ytdGoals": "0"
              },
              "subbed_in": null,
              "subbed_out": null,
              "url": "https://www.espn.com/nhl/player/_/id/2555315"
            }
          ],
          "descriptions": [
            "Total shots blocked."
          ],
          "display_name": null,
          "keys": [
            "blockedShots"
          ],
          "labels": [
            "BS"
          ],
          "name": "forwards",
          "totals": null
        }
      ],
      "display_name": "Columbus Blue Jackets",
      "home_away": "away",
      "team_id": "29"
    }
  ]
}
```

### Notes

- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/boxscore.json`](../../../catalog/models/espn/boxscore.json) · Store page: https://www.sandbase.ai/model/espn/boxscore
