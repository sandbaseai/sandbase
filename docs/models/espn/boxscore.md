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
  -d '{"model": "espn/boxscore", "event_id": "401892533", "league": "nhl", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/boxscore', {'event_id': '401892533', 'league': 'nhl', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/boxscore", {
  "event_id": "401892533",
  "league": "nhl",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/boxscore", sandbase.Params{
	"event_id": "401892533",
	"league": "nhl",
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

The ESPN Boxscore API returns game summary details, period-by-period linescores, team game leaders, and complete player-level stat lines across categories for a single match. It requires an ESPN event ID along with sport and league slugs. The response handles multiple sports generically, maintaining sport-specific statistical keys and descriptions.

### Use cases

- Audit sports betting player prop settlements such as shots on goal, points, assists, or passing yards.
- Display detailed post-game box score tables with period-by-period breakdowns on sport scoreboards.
- Extract individual athlete playing time and detailed in-game performance metrics for fantasy sports tracking.
- Compare team leaders across primary counting statistics such as goals, assists, and points after game completion.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/boxscore" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": "401892533", "league": "nhl", "sport": "hockey"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | string | Yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, nhl, nba, mlb, wnba, college-football; football (soccer): eng.1, ger.1, ger.2, ger.dfb_pokal, aut.1, esp.1, ita.1, fra.1, ned.1, usa.1, usa.nwsl, uefa.champions (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, hockey, basketball, baseball, soccer (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1797262439102,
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

### Response fields

| Field | Meaning |
|---|---|
| `event.status.name` | Internal status code indicating the game state, such as STATUS_FINAL for completed games. |
| `event.competitors[].score` | Final score for the team formatted as a string. |
| `linescores[].periods[].value` | Numeric score recorded by the team during a specific period or quarter. |
| `leaders[].categories[].leaders[].athlete_id` | Unique ESPN identifier for the athlete leading a statistical category for their team. |
| `teams[].categories[].name` | Statistical grouping name for athlete stat lines, such as forwards, passing, or batting. |
| `teams[].categories[].athletes[].stats.timeOnIce` | Total active game time logged by the player, formatted as MM:SS. |
| `teams[].categories[].athletes[].stats.shotsTotal` | Total number of shots directed on goal by the player during the contest. |
| `player_stats_available` | Boolean flag indicating whether individual player stat lines are present in the response. |

### Notes

- Retrieve required `event_id` values from endpoints like [espn/team-schedule](/apis/espn/team-schedule), and verify league slugs via [espn/leagues](/apis/espn/leagues).
- Scheduled games that have not yet started will return an empty `teams` array alongside a note explaining the absence of player lines.
- Missing athlete stat cells are normalized to `null` if the upstream stat values do not align with category keys, while extra cells are discarded.
- Requests for invalid event IDs or events belonging to a different league will return a `not_found` error.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/boxscore.json`](../../../catalog/models/espn/boxscore.json) · Store page: https://www.sandbase.ai/model/espn/boxscore
