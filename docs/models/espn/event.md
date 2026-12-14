# ESPN Event API: pricing, parameters and code examples

`espn/event` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read a specific game/match (status, score, team statistics, goals with scorers and assists, cards, substitutions, recent form, head-to-head) after finding its event_id in scoreboard or team_schedule; use `boxscore` for…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/event", "event_id": "401872932", "league": "nfl", "sport": "football"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/event', {'event_id': '401872932', 'league': 'nfl', 'sport': 'football'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/event", {
  "event_id": "401872932",
  "league": "nfl",
  "sport": "football"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/event", sandbase.Params{
	"event_id": "401872932",
	"league": "nfl",
	"sport": "football",
})
```

Same call via the path form: `POST /v1/api/espn/event` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `event_id` | string | yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$.  |

## Details

The ESPN Event API retrieves a detailed summary for a single game or match, including current status, final or live scores, team box-score statistics, key scoring events, venue information, and recap headlines. It requires the target `sport`, `league` slug, and numeric `event_id`. For soccer matches, it also provides historical context like recent form and head-to-head records when available.

### Use cases

- Displaying live match status, running scorelines, and key plays on a game detail page.
- Presenting aggregate team statistics such as total first downs or passing first downs after a contest.
- Reviewing historical scoring sequences, including play descriptions, periods, and timestamps.
- Showing venue location, official assignments, and final attendance numbers for completed fixtures.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/event" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": "401872932", "league": "nfl", "sport": "football"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | string | Yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "attendance": 60644,
  "event": {
    "attendance": null,
    "broadcasts": [
      "Prime Video"
    ],
    "competitors": [
      {
        "abbreviation": "BUF",
        "athlete_id": null,
        "display_name": "Buffalo Bills",
        "form": null,
        "home_away": "home",
        "location": "Buffalo",
        "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/buf.png",
        "order": 0,
        "rank": null,
        "records": [
          {
            "name": null,
            "summary": "2-0",
            "type": "total"
          }
        ],
        "score": "41",
        "score_value": 41,
        "short_display_name": null,
        "team_id": "2",
        "type": null,
        "uid": "s:20~l:28~t:2",
        "url": "https://www.espn.com/nfl/team/_/name/buf/buffalo-bills",
        "winner": true
      }
    ],
    "end_time": null,
    "event_id": "401872932",
    "name": null,
    "neutral_site": false,
    "season": {
      "name": null,
      "type": 2,
      "year": 2026
    },
    "short_name": null,
    "start_time": "2026-09-18T00:15Z",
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
    "uid": "s:20~l:28~e:401872932",
    "url": "https://www.espn.com/nfl/game/_/gameId/401872932/lions-bills",
    "venue": null,
    "week": 2
  },
  "key_plays": [
    {
      "athletes": [],
      "away_score": 0,
      "clock": "9:09",
      "home_score": 7,
      "id": "401872932317",
      "period": 1,
      "score_value": null,
      "scoring_play": true,
      "team_id": "2",
      "text": "Josh Allen 1 Yd Rush (Tyler Bass Kick)",
      "type": "Rushing Touchdown",
      "type_id": "68",
      "wallclock": null
    }
  ],
  "key_plays_note": null,
  "last_updated": "2026-09-18T03:28:45Z",
  "league": {
    "abbreviation": "NFL",
    "id": "28",
    "name": "National Football League",
    "season": null,
    "slug": "nfl",
    "uid": "s:20~l:28"
  },
  "observed_at_ms": 1797262444940,
  "officials": [
    {
      "name": "Derick Bowers",
      "position": "Down Judge"
    }
  ],
  "recap": {
    "description": "— Forget the official name of the Buffalo Bills' new stadium. It’s Josh Allen’s house.",
    "headline": "Josh Allen opens the Bills' new stadium with a 5-TD outing in a 41-31 win over the Lions",
    "published": "2026-09-18T03:39:36Z"
  },
  "sport": "football",
  "team_statistics": [
    {
      "abbreviation": "DET",
      "display_name": "Detroit Lions",
      "home_away": "away",
      "statistics": [
        {
          "abbreviation": null,
          "display_value": "24",
          "label": "1st Downs",
          "name": "firstDowns",
          "value": 24
        }
      ],
      "team_id": "8"
    }
  ],
  "team_statistics_note": null,
  "venue": {
    "city": "Orchard Park",
    "country": "USA",
    "id": "11938",
    "indoor": null,
    "name": "Highmark Stadium",
    "state": "NY"
  }
}
```

### Response fields

| Field | Meaning |
|---|---|
| `event.status.description` | Current textual state of the event, such as 'Final' or period descriptions. |
| `event.competitors[].score` | Total points or goals scored by the competitor as a string. |
| `event.competitors[].winner` | Boolean flag indicating whether the competitor won the contest. |
| `event.start_time` | Scheduled kickoff or start time of the event formatted as an ISO 8601 UTC timestamp. |
| `key_plays[].text` | Descriptive text outlining a scoring play, substitution, card, or match event. |
| `key_plays[].clock` | Game clock time remaining or elapsed when the play occurred (e.g., '9:09'). |
| `team_statistics[].statistics[].display_value` | Formatted team statistical total corresponding to the given label and category name. |
| `venue.name` | Full name of the stadium or arena hosting the event. |
| `recap.headline` | Post-game editorial headline summarizing the result. |

### Notes

- Mismatched league and sport parameters or invalid event IDs result in a not-found status rather than corrected mappings.
- For competitions with missing statistical tracking, `team_statistics[].statistics` will be null, and `team_statistics_note` will explain data unavailability.
- Player-level statistical lines and period-by-period linescores are excluded from this endpoint; use [espn/boxscore](/apis/espn/boxscore) to retrieve them.
- Event IDs can be retrieved for a specific team by calling [espn/team-schedule](/apis/espn/team-schedule).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/event.json`](../../../catalog/models/espn/event.json) · Store page: https://www.sandbase.ai/model/espn/event
