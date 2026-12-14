# ESPN Player Season Stats API: pricing, parameters and code examples

`espn/player-season-stats` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read a football (soccer) player's season line in one competition (appearances, minutes, goals, assists, shots, cards, saves), e.g.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/player-season-stats", "athlete_id": "142200", "league": "ger.1"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/player-season-stats', {'athlete_id': '142200', 'league': 'ger.1'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/player-season-stats", {
  "athlete_id": "142200",
  "league": "ger.1"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/player-season-stats", sandbase.Params{
	"athlete_id": "142200",
	"league": "ger.1",
})
```

Same call via the path form: `POST /v1/api/espn/player-season-stats` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string |  | Only `soccer` (football): ESPN's statistics feed this reads differs for other sports. Optional.  |
| `league` | string | yes | ESPN football (soccer) league slug: eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1,…  |
| `season` | number |  | Season start year (2025 = 2025-26). Default: ESPN's current season.  |
| `athlete_id` | string | yes | ESPN athlete id (from leaders / roster / search / event key plays). Pattern: ^[0-9]+$.  |

## Details

Returns a football (soccer) player's detailed season statistics for a specific competition, organized into defensive, general, offensive, and goalkeeping categories. It requires an athlete ID and league slug, with an optional season year and sport parameter. You also get basic biographical context including player name, position, and club team ID.

### Use cases

- Displaying comprehensive player performance profiles across an entire domestic or continental campaign.
- Evaluating specific metrics such as blocked shots, tackles, and appearances for scouting and match analysis.
- Comparing outfield or goalkeeper statistics between different seasons for a given player.
- Enriching player profile cards alongside biographical data retrieved from other endpoints.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/player-season-stats" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"athlete_id": "142200", "league": "ger.1"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `athlete_id` | string | Yes | ESPN athlete id (from leaders / roster / search / event key plays). Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN football (soccer) league slug: eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1, usa.1 MLS, mex.1, uefa.champions, uefa.europa, uefa.europa.conf (from `leagues` with sport soccer). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `season` | number | No | Season start year (2025 = 2025-26). Default: ESPN's current season. |
| `sport` | string | No | Only `soccer` (football): ESPN's statistics feed this reads differs for other sports. Optional. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "athlete": {
    "athlete_id": "142200",
    "display_name": "Harry Kane",
    "position": "F",
    "team_id": "132"
  },
  "categories": [
    {
      "display_name": "Defensive",
      "name": "defensive",
      "stats": [
        {
          "abbreviation": "SHBLK",
          "display_name": "Shots Blocked",
          "display_value": "15",
          "name": "blockedShots",
          "value": 15
        }
      ]
    }
  ],
  "league": "ger.1",
  "note": "ESPN sends wins, draws, losses, winPct, avgRatingFromCorrespondent, avgRatingFromDataFeed, avgRatingFromEditor, avgRatingFromUser as 0 for a player with 10 a...",
  "observed_at_ms": 1797262455083,
  "season": {
    "year": 2026
  },
  "split": "Total",
  "sport": "soccer"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `athlete.athlete_id` | Unique numerical identifier for the player formatted as a string. |
| `athlete.display_name` | Full name of the athlete. |
| `athlete.position` | Field position abbreviation for the player, such as F for forward. |
| `athlete.team_id` | Unique identifier of the club the athlete represented during the given season. |
| `categories[].name` | Internal machine-readable name of the statistical group, such as defensive, general, or goalKeeping. |
| `categories[].stats[].name` | Internal metric name, such as appearances, blockedShots, or cleanSheet. |
| `categories[].stats[].value` | Numeric count or measurement for the metric, or null if the underlying feed lacks valid data. |
| `categories[].stats[].display_value` | Formatted string representation of the statistical value, or null. |
| `season.year` | Four-digit starting year representing the competition season. |
| `note` | Informational note explaining adjusted values, such as converting unrecorded ratings or match outcomes to null. |

### Notes

- Player IDs can be discovered using [espn/leaders](/apis/espn/leaders) or [espn/roster](/apis/espn/roster).
- Omitting the `season` parameter defaults to the current active season for the chosen league.
- Non-soccer sport values return an `invalid_input` error, while requesting a player, league, or season combination with no recorded stats returns `not_found`.
- Ratings and win/draw/loss counts that are sent as zero for active players are converted to `null` with a descriptive message in the `note` field.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/player-season-stats.json`](../../../catalog/models/espn/player-season-stats.json) · Store page: https://www.sandbase.ai/model/espn/player-season-stats
