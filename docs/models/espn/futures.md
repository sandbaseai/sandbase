# ESPN Futures API: pricing, parameters and code examples

`espn/futures` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read current betting odds (American format) for a team or player to win a title, make the Final Four or playoffs, win a conference or an award, or list every futures market ESPN prices for a league season.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/futures", "league": "mens-college-basketball", "sport": "basketball"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/futures', {'league': 'mens-college-basketball', 'sport': 'basketball'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/futures", {
  "league": "mens-college-basketball",
  "sport": "basketball"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/futures", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "basketball",
})
```

Same call via the path form: `POST /v1/api/espn/futures` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug: basketball, football (from `leagues`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug, e.g. mens-college-basketball, nba, nfl, college-football (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$.  |
| `season` | number |  | ESPN season year: the year the season ends for basketball (2026-27 = 2027), the calendar year for football (2026). Default: ESPN's current season for the league (one extra request to…  |
| `team_id` | string |  | Keep only books for this ESPN team id (e.g. USC 30) and the markets that have one. Pattern: ^[0-9]+$.  |
| `market_id` | string |  | Read one market by its id (from `markets[].market_id`, e.g. 232692 National Championship Winner). Unknown id: `not_found`. Pattern: ^[0-9]+$.  |
| `athlete_id` | string |  | Keep only books for this ESPN athlete id (award markets) and the markets that have one. Pattern: ^[0-9]+$.  |

## Details

This API retrieves betting futures and odds markets for an ESPN league season, including championship winners, playoff qualification, conference titles, and individual player awards. It requires the `sport` and `league` slugs, with optional filters for `season`, `market_id`, `team_id`, or `athlete_id`. Results include odds lines in American odds format mapped to teams or athletes under each odds provider.

### Use cases

- Monitor championship and conference title futures odds across a league for a specific season.
- Track player award betting odds, such as the Wooden Award or MVP races.
- Filter odds lines specifically for a single team or athlete using their identifier.
- Query a single betting market by its unique market identifier.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/futures" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "basketball"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `athlete_id` | string | No | Keep only books for this ESPN athlete id (award markets) and the markets that have one. Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN league slug, e.g. mens-college-basketball, nba, nfl, college-football (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `market_id` | string | No | Read one market by its id (from `markets[].market_id`, e.g. 232692 National Championship Winner). Unknown id: `not_found`. Pattern: ^[0-9]+$. |
| `season` | number | No | ESPN season year: the year the season ends for basketball (2026-27 = 2027), the calendar year for football (2026). Default: ESPN's current season for the league (one extra request to `sports.core.api.espn.com/v2/sports/{sport}/leagues/{league}`). |
| `sport` | string | Yes | ESPN sport slug: basketball, football (from `leagues`). Pattern: ^[a-z][a-z0-9-]*$. |
| `team_id` | string | No | Keep only books for this ESPN team id (e.g. USC 30) and the markets that have one. Pattern: ^[0-9]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "filter": {
    "athlete_id": null,
    "team_id": null
  },
  "league": "mens-college-basketball",
  "market_count": 14,
  "markets": [
    {
      "api_url": "https://sports.core.api.espn.com/v2/sports/basketball/leagues/mens-college-basketball/seasons/2027/futures/6100?lang=en&region=us",
      "book_count": 73,
      "display_name": "NCAA(M) - Wooden Award",
      "market_id": "6100",
      "name": "NCAA(M) - Wooden Award",
      "providers": [
        {
          "active": true,
          "books": [
            {
              "athlete_id": "5187600",
              "team_id": null,
              "value": "+750"
            }
          ],
          "name": "DraftKings",
          "priority": 1,
          "provider_id": "100"
        }
      ]
    }
  ],
  "observed_at_ms": 1797262446535,
  "page_count": 1,
  "season": 2027,
  "sport": "basketball"
}
```

### Response fields

| Field | Meaning |
|---|---|
| `league` | The ESPN league identifier string, such as mens-college-basketball. |
| `season` | The four-digit year for the season, representing the championship year. |
| `market_count` | The total number of futures markets returned in the response. |
| `markets[].market_id` | The unique numeric identifier for the betting market. |
| `markets[].display_name` | The human-readable title of the futures market. |
| `markets[].book_count` | The count of individual betting entries or participants listed in the market. |
| `markets[].providers[].name` | The name of the sportsbook or provider offering the odds, such as DraftKings. |
| `markets[].providers[].books[].team_id` | The ESPN team identifier string associated with the odds entry, or null if player-focused. |
| `markets[].providers[].books[].athlete_id` | The ESPN athlete identifier string associated with the odds entry, or null if team-focused. |
| `markets[].providers[].books[].value` | The betting price formatted as an American odds string (for example, +750 or -122). |

### Notes

- Values for `sport` and `league` can be discovered via [espn/leagues](/apis/espn/leagues).
- If `season` is omitted, the API defaults to ESPN's current season for the specified league.
- Filtering by `team_id` or `athlete_id` restricts results to markets that include that participant, returning `not_found` if no markets contain them.
- Cross-reference player details using `athlete_id` with [espn/player](/apis/espn/player) or team information via [espn/team](/apis/espn/team).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/futures.json`](../../../catalog/models/espn/futures.json) · Store page: https://www.sandbase.ai/model/espn/futures
