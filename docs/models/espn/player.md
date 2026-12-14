# ESPN Player API: pricing, parameters and code examples

`espn/player` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read a player's bio and season-by-season statistics after finding the athlete_id in roster or search.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/player", "athlete_id": "3139477", "league": "nfl", "sport": "football"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/player', {'athlete_id': '3139477', 'league': 'nfl', 'sport': 'football'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/player", {
  "athlete_id": "3139477",
  "league": "nfl",
  "sport": "football"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/player", sandbase.Params{
	"athlete_id": "3139477",
	"league": "nfl",
	"sport": "football",
})
```

Same call via the path form: `POST /v1/api/espn/player` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `athlete_id` | string | yes | ESPN athlete id (from roster / search / boxscore / event key plays; the number in an espn.com player URL). Not an MLB.com/MLBAM, Baseball-Reference or other site's id. Pattern: ^[0-9]+$.  |
| `include_statistics` | boolean |  | Include statistics.  |

## Details

The ESPN Player API returns an athlete's biographical profile, current team affiliation, and season-by-season career statistics. It requires a sport slug, league slug, and an ESPN-specific numeric athlete ID. Career statistics can optionally be excluded via the include_statistics parameter.

### Use cases

- Display an athlete's core bio including height, weight, age, draft history, college, and current team.
- Render career stat tables broken down by season and sport-specific categories like passing, rushing, or receiving.
- Fetch current-season headline stats from the season summary for quick player cards or scoreboards.
- Retrieve the direct CDN URL for a player's official headshot image.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/player" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"athlete_id": "3139477", "league": "nfl", "sport": "football"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `athlete_id` | string | Yes | ESPN athlete id (from roster / search / boxscore / event key plays; the number in an espn.com player URL). Not an MLB.com/MLBAM, Baseball-Reference or other site's id. Pattern: ^[0-9]+$. |
| `include_statistics` | boolean | No | Include statistics. |
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "athlete": {
    "active": true,
    "age": 31,
    "athlete_id": "3139477",
    "birth_place": "Whitehouse, TX",
    "citizenship": null,
    "college": "Texas Tech",
    "date_of_birth": "9/17/1995",
    "debut_year": 2017,
    "display_name": "Patrick Mahomes",
    "draft": "2017: Rd 1, Pk 10 (KC)",
    "experience": "10th Season",
    "first_name": "Patrick",
    "full_name": "Patrick Mahomes",
    "guid": "37d87523-280a-9d4a-0adb-22cfc6d3619c",
    "headshot": "https://a.espncdn.com/i/headshots/nfl/players/full/3139477.png",
    "height": "6' 2\"",
    "jersey": "15",
    "last_name": "Mahomes",
    "position": {
      "abbreviation": "QB",
      "display_name": "Quarterback",
      "id": "8",
      "name": "Quarterback"
    },
    "status": "Active",
    "team": {
      "abbreviation": "KC",
      "display_name": "Kansas City Chiefs",
      "location": "Kansas City",
      "slug": "kansas-city-chiefs",
      "team_id": "12",
      "uid": "s:20~l:28~t:12",
      "url": "https://www.espn.com/nfl/team/_/name/kc/kansas-city-chiefs"
    },
    "uid": "s:20~l:28~a:3139477",
    "url": "https://www.espn.com/nfl/player/_/id/3139477/patrick-mahomes",
    "weight": "225 lbs"
  },
  "league": {
    "id": "28",
    "name": "National Football League",
    "slug": "nfl"
  },
  "observed_at_ms": 1797262451781,
  "season": {
    "name": "Regular Season",
    "type": 2,
    "year": 2026
  },
  "season_summary": {
    "display_name": "2026 regular season stats",
    "statistics": [
      {
        "abbreviation": "YDS",
        "display_name": "Passing Yards",
        "display_value": "3,441",
        "name": "passingYards",
        "value": 3441
      }
    ]
  },
  "sport": "football",
  "statistics": {
    "categories": [
      {
        "descriptions": [
          "Games Played"
        ],
        "display_name": "Passing",
        "display_names": [
          "Games Played"
        ],
        "labels": [
          "GP"
        ],
        "name": "passing",
        "names": [
          "gamesPlayed"
        ],
        "seasons": [
          {
            "position": "QB",
            "season_name": "2017",
            "season_year": 2017,
            "team_id": "12",
            "team_slug": "kansas-city-chiefs",
            "values": [
              "1"
            ]
          }
        ],
        "totals": [
          "139"
        ]
      }
    ],
    "glossary": [
      {
        "abbreviation": "1-19\t",
        "displayName": "FGM 1-19 yards"
      }
    ],
    "season_type": "2"
  },
  "statistics_unavailable_reason": null
}
```

### Response fields

| Field | Meaning |
|---|---|
| `athlete.display_name` | Full name of the athlete as formatted for display. |
| `athlete.status` | Current roster status of the athlete, such as 'Active'. |
| `athlete.headshot` | URL to the athlete's official headshot image. |
| `athlete.team.display_name` | Full display name of the athlete's current team. |
| `season_summary.statistics[].display_value` | Formatted string value for a headline stat in the current season. |
| `statistics.categories[].name` | Machine-readable identifier for the statistical category, such as 'passing' or 'rushing'. |
| `statistics.categories[].labels[]` | Column header abbreviations for the category metrics, aligned with the values array. |
| `statistics.categories[].seasons[].values[]` | Recorded statistical values for the season as string entries matching the order of labels. |
| `statistics.categories[].totals[]` | Career aggregate values across all recorded seasons for each metric in the category. |
| `statistics_unavailable_reason` | Error message or explanation when the career statistics object is null, otherwise null. |

### Notes

- The athlete_id parameter must be an ESPN numeric ID (found in player URLs or via [espn/roster](/apis/espn/roster)); third-party IDs like MLBAM or Baseball-Reference will return a not_found error.
- Career statistics often return null for soccer athletes; when null, check season_summary for basic current-year metrics or query [espn/player-season-stats](/apis/espn/player-season-stats) for competition-specific lines.
- Metric names, column counts, and category labels vary by sport and are preserved verbatim as formatted by ESPN.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/player.json`](../../../catalog/models/espn/player.json) · Store page: https://www.sandbase.ai/model/espn/player
