# ESPN Roster API: pricing, parameters and code examples

`espn/roster` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Get athlete_id values and roster details for a team; feed athlete_id to `player`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/roster", "league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/roster', {'league': 'mens-college-basketball', 'sport': 'hockey', 'team_id': '30'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/roster", {
  "league": "mens-college-basketball",
  "sport": "hockey",
  "team_id": "30"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/roster", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "hockey",
	"team_id": "30",
})
```

Same call via the path form: `POST /v1/api/espn/roster` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Page size (default 100, max 200).  |
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `offset` | number |  | Zero-based offset into the full upstream list.  |
| `team_id` | string | yes | ESPN team id. Pattern: ^[0-9]+$.  |

## Details

A team's current roster from `site.api.espn.com/apis/site/v2/sports/{sport}/{league}/teams/{team_id}/roster`, flattened to one player list (NFL unit groups such as offense/defense/practiceSquad become `group`) in a bounded window (`offset`/`limit`, default 100) with `next_offset`: athlete_id, names, jersey, position, age, date of birth, height/weight (raw inches/pounds and display), birthplace, citizenship (soccer), college and experience (NFL), status, injuries, headshot, player URL; plus coaches and season. An unknown team_id is `not_found`.

### When to use

Get athlete_id values and roster details for a team; feed athlete_id to `player`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/roster" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `limit` | number | No | Page size (default 100, max 200). |
| `offset` | number | No | Zero-based offset into the full upstream list. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |
| `team_id` | string | Yes | ESPN team id. Pattern: ^[0-9]+$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "coaches": [
    {
      "experience": null,
      "first_name": "Arsene",
      "id": "5",
      "last_name": "Wenger"
    }
  ],
  "count": 5,
  "groups": [],
  "league": "eng.1",
  "limit": 5,
  "next_offset": 5,
  "observed_at_ms": 1790018251888,
  "offset": 0,
  "players": [
    {
      "age": 31,
      "athlete_id": "169532",
      "birth_place": null,
      "citizenship": "Spain",
      "college": null,
      "date_of_birth": "1994-10-03T07:00Z",
      "debut_year": null,
      "display_name": "Kepa Arrizabalaga",
      "experience_years": null,
      "first_name": "Kepa",
      "full_name": "Kepa Arrizabalaga",
      "group": null,
      "headshot": null,
      "height": "6' 2\"",
      "height_in": 74,
      "injuries": [],
      "jersey": "13",
      "last_name": "Arrizabalaga",
      "position": {
        "abbreviation": "G",
        "display_name": "Goalkeeper",
        "id": "1",
        "name": "Goalkeeper"
      },
      "short_name": "K. Arrizabalaga",
      "status": "Active",
      "uid": "s:600~a:169532",
      "url": "https://www.espn.com/soccer/player/_/id/169532/kepa-arrizabalaga",
      "weight": "183 lbs",
      "weight_lb": 183
    }
  ],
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
  "total": 27
}
```

### Notes

- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/roster.json`](../../../catalog/models/espn/roster.json) · Store page: https://www.sandbase.ai/model/espn/roster
