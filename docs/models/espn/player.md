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
  -d '{"model": "espn/player", "athlete_id": "5080172", "league": "mens-college-basketball", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/player', {'athlete_id': '5080172', 'league': 'mens-college-basketball', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/player", {
  "athlete_id": "5080172",
  "league": "mens-college-basketball",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/player", sandbase.Params{
	"athlete_id": "5080172",
	"league": "mens-college-basketball",
	"sport": "hockey",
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

One athlete's public profile from `site.web.api.espn.com/apis/common/v3/sports/{sport}/{league}/athletes/{athlete_id}` (identity, position, current team, status, age, birth date/place, height, weight, experience, draft, college, headshot) and, unless `include_statistics` is false, career statistics by season from `.../athletes/{athlete_id}/stats`: ESPN's categories with labels, stat names, display names, per-season rows (team, position, values as ESPN prints them) and career totals. Stat names and units are sport-specific and kept verbatim; a player without a statistics page keeps `statistics: null` with a warning. `athlete_id` is ESPN's own athlete id (the number in an espn.com player URL, or from `search`, `roster`, `boxscore`), not MLB.com/MLBAM, Baseball-Reference or another site's id: an id ESPN does not know is `not_found` with a message that says so; resolve a name with `search` first. A football (soccer) player's full line for one competition and season (appearances, minutes, goals, assists, shots, cards, saves) is `player_season_stats`. ESPN's career statistics endpoint answers 404 for many soccer players (goalkeepers included); then `statistics` is null with `statistics_unavailable_reason`, and `season_summary` carries the bio's current-season headline stats (saves, clean sheets, goals against for a goalkeeper).

### When to use

Read a player's bio and season-by-season statistics after finding the athlete_id in roster or search.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/player" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"athlete_id": "5080172", "league": "mens-college-basketball", "sport": "hockey"}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
  "observed_at_ms": 1790018267623,
  "season": {
    "name": "Regular Season",
    "type": 2,
    "year": 2026
  },
  "season_summary": null,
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
          "128"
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

### Notes

- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/player.json`](../../../catalog/models/espn/player.json) · Store page: https://www.sandbase.ai/model/espn/player
