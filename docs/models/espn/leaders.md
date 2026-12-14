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
  -d '{"model": "espn/leaders", "league": "mens-college-basketball"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/leaders', {'league': 'mens-college-basketball'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/leaders", {
  "league": "mens-college-basketball"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/leaders", sandbase.Params{
	"league": "mens-college-basketball",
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

Football (soccer) league leaders from `site.web.api.espn.com/apis/site/v2/sports/soccer/{league}/statistics[?season=]`: the top scorers (goals, Torschützenliste) and assist leaders ESPN ranks for one competition and season, up to 50 each. Every leader has a rank (1, 2, 2, 4 on ties), athlete_id, name, club (team_id, name, abbreviation), matches played, the value and ESPN's display text ("Matches: 32, Goals: 36"). Verified for eng.1, ger.1, ger.2, ger.dfb_pokal, aut.1, esp.1, ita.1, fra.1, ned.1, por.1, usa.1, uefa.champions, uefa.europa and sui.1 (2025-26). Without `season` ESPN returns the current season. ESPN always echoes its current season, so a requested season is reported as requested and `season.name` is set only for the current one. `limit` keeps the first N per category (default 20, max 50); the result is partial when ESPN lists more. A season or competition ESPN lists no leaders for (season 2030, aut.2) is `not_found`; a sport other than soccer is `invalid_input`.

### When to use

Find a football (soccer) league's top scorers or assist leaders (Torjäger, Golden Boot race) for the current or a past season; feed athlete_id to `player_season_stats`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/leaders" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball"}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "abbreviation": "G",
      "count": 5,
      "display_name": "Goals",
      "leaders": [
        {
          "athlete_id": "142200",
          "display_value": "Matches: 32, Goals: 36",
          "matches": 32,
          "name": "Harry Kane",
          "rank": 1,
          "team": {
            "abbreviation": "MUN",
            "name": "Bayern Munich",
            "team_id": "132"
          },
          "value": 36
        }
      ],
      "name": "goalsLeaders",
      "total": 50
    }
  ],
  "league": {
    "abbreviation": "Bundesliga",
    "id": "720",
    "name": "German Bundesliga",
    "slug": "ger.1"
  },
  "limit": 5,
  "observed_at_ms": 1795489733467,
  "season": {
    "name": null,
    "year": 2023
  },
  "sport": "soccer"
}
```

### Notes

- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/leaders.json`](../../../catalog/models/espn/leaders.json) · Store page: https://www.sandbase.ai/model/espn/leaders
