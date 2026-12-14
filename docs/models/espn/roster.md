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
  -d '{"model": "espn/roster", "league": "eng.1", "sport": "soccer", "team_id": "359"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/roster', {'league': 'eng.1', 'sport': 'soccer', 'team_id': '359'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/roster", {
  "league": "eng.1",
  "sport": "soccer",
  "team_id": "359"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/roster", sandbase.Params{
	"league": "eng.1",
	"sport": "soccer",
	"team_id": "359",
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

This API returns the current roster, coaching staff, and season metadata for a specified sports team. It requires the sport slug, league slug, and numerical team ID. The response flattens the roster into a single paginated list of players with biological, positional, and status details.

### Use cases

- Look up athlete IDs for an entire team roster to pass into the player endpoint.
- Display a team's active depth chart with player jersey numbers, positions, and physical stats.
- Monitor roster-level injury statuses and active designations across a squad.
- Retrieve coaching staff records alongside team standing and record summaries.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/roster" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "eng.1", "sport": "soccer", "team_id": "359"}'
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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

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
  "count": 33,
  "groups": [],
  "league": "eng.1",
  "limit": 100,
  "next_offset": null,
  "observed_at_ms": 1797262469324,
  "offset": 0,
  "players": [
    {
      "age": 32,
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
    "record_summary": "10-4-1",
    "season_summary": "2026-27",
    "standing_summary": "1st in English Premier League",
    "team_id": "359",
    "url": "https://www.espn.com/soccer/club/_/id/359/arsenal"
  },
  "total": 33
}
```

### Response fields

| Field | Meaning |
|---|---|
| `players[].athlete_id` | Unique ESPN identifier for the player as a string. |
| `players[].jersey` | Uniform number assigned to the player. |
| `players[].position.abbreviation` | Standard short code for the player's position, such as 'G' for goalkeeper. |
| `players[].height_in` | Player height represented as an integer in inches. |
| `players[].weight_lb` | Player weight represented as an integer in pounds. |
| `players[].status` | Current roster availability status, such as 'Active'. |
| `coaches[].id` | Unique identifier for the coach. |
| `team.record_summary` | Current win-loss-draw record string for the team. |
| `next_offset` | Zero-based index for requesting the next page of players, or null if no further pages exist. |

### Notes

- Pagination is controlled using `limit` (default 100, maximum 200) and zero-based `offset` parameters.
- If the provided `team_id` is invalid or unrecognized, the endpoint returns a `not_found` error.
- Valid `sport` and `league` values can be discovered using [espn/leagues](/apis/espn/leagues), and individual player IDs from `players[].athlete_id` can be queried in [espn/player](/apis/espn/player).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/roster.json`](../../../catalog/models/espn/roster.json) · Store page: https://www.sandbase.ai/model/espn/roster
