# ESPN Leaders API: pricing, parameters and code examples

`espn/leaders` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Find a football (soccer) league's top scorers or assist leaders (Torjäger, Golden Boot race) for the current or a past season; feed athlete_id to `player_season_stats`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/leaders", "league": "eng.1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/leaders', {'league': 'eng.1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/leaders", {
  "league": "eng.1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/leaders", sandbase.Params{
	"league": "eng.1",
})
```

Same call via the path form: `POST /v1/api/espn/leaders` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `limit` | number |  | Leaders kept per category (default 20, max 50).  |
| `sport` | string |  | Only `soccer` (football): ESPN's statistics feed this reads differs for other sports. Optional.  |
| `league` | string | yes | ESPN football (soccer) league slug: eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1,…  |
| `season` | number |  | Season start year (2025 = 2025-26). Default: ESPN's current season.  |

## Details

Returns statistical league leaders for football (soccer) competitions, detailing top goalscorers and assist leaders for a specified season. It requires a valid soccer league slug such as `eng.1` or `esp.1` and accepts optional parameters for the season year and leader count limit.

### Use cases

- Track the Golden Boot or top scorer race across major European domestic leagues.
- Display current-season assist leaderboards inside team or competition hub pages.
- Collect historical top scorer records by querying past competition season years.
- Extract player identifiers to fetch detailed metrics from [espn/player-season-stats](/apis/espn/player-season-stats).

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/leaders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "eng.1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `league` | string | Yes | ESPN football (soccer) league slug: eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1, usa.1 MLS, mex.1, uefa.champions, uefa.europa, uefa.europa.conf (from `leagues` with sport soccer). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `limit` | number | No | Leaders kept per category (default 20, max 50). |
| `season` | number | No | Season start year (2025 = 2025-26). Default: ESPN's current season. |
| `sport` | string | No | Only `soccer` (football): ESPN's statistics feed this reads differs for other sports. Optional. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "abbreviation": "G",
      "count": 20,
      "display_name": "Goals",
      "leaders": [
        {
          "athlete_id": "253989",
          "display_value": "Matches: 15, Goals: 13",
          "matches": 15,
          "name": "Erling Haaland",
          "rank": 1,
          "team": {
            "abbreviation": "MNC",
            "name": "Manchester City",
            "team_id": "382"
          },
          "value": 13
        }
      ],
      "name": "goalsLeaders",
      "total": 50
    }
  ],
  "league": {
    "abbreviation": "Premier League",
    "id": "700",
    "name": "English Premier League",
    "slug": "eng.1"
  },
  "limit": 20,
  "observed_at_ms": 1797262453673,
  "season": {
    "name": "2026-27 English Premier League",
    "year": 2026
  },
  "sport": "soccer"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `categories[].name` | Identifier for the metric category, such as `goalsLeaders` or `assistsLeaders`. |
| `categories[].leaders[].rank` | Leaderboard rank position as an integer, handling ties by assigning equal ranks. |
| `categories[].leaders[].athlete_id` | Unique ESPN string identifier for the athlete. |
| `categories[].leaders[].name` | Full name of the player. |
| `categories[].leaders[].team.team_id` | Unique ESPN identifier for the player's club. |
| `categories[].leaders[].matches` | Total number of matches played by the athlete in this competition and season. |
| `categories[].leaders[].value` | Total count of goals scored or assists provided. |
| `categories[].leaders[].display_value` | Formatted summary string of the player's appearances and recorded statistic. |
| `season.year` | Start year representing the competition season (e.g., 2025 for the 2025–26 season). |

### Notes

- The `limit` parameter controls the number of leaders returned per category, defaulting to 20 with a maximum of 50.
- Valid league slugs can be discovered via [espn/leagues](/apis/espn/leagues) filtered by the soccer sport.
- When `season` is omitted, data defaults to the current season; requesting invalid leagues or unsupported seasons results in a `not_found` error.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/leaders.json`](../../../catalog/models/espn/leaders.json) · Store page: https://www.sandbase.ai/model/espn/leaders
