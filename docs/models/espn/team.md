# ESPN Team API: pricing, parameters and code examples

`espn/team` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read a team's record, standing and next fixture by team_id.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/team", "league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/team', {'league': 'mens-college-basketball', 'sport': 'hockey', 'team_id': '30'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/team", {
  "league": "mens-college-basketball",
  "sport": "hockey",
  "team_id": "30"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/team", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "hockey",
	"team_id": "30",
})
```

Same call via the path form: `POST /v1/api/espn/team` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `team_id` | string | yes | ESPN team id (from teams / scoreboard competitors / search). Pattern: ^[0-9]+$.  |

## Details

One team from `site.api.espn.com/apis/site/v2/sports/{sport}/{league}/teams/{team_id}`: identity, current record items with ESPN's stat names, standing summary (e.g. "1st in AFC East"), group/division ids, home venue and the next scheduled event(s). An unknown team_id is `not_found`.

### When to use

Read a team's record, standing and next fixture by team_id.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/team" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "hockey", "team_id": "30"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |
| `team_id` | string | Yes | ESPN team id (from teams / scoreboard competitors / search). Pattern: ^[0-9]+$. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "group": {
    "id": "4",
    "is_conference": false,
    "parent_id": "8"
  },
  "league": "nfl",
  "next_events": [
    {
      "attendance": 60644,
      "broadcasts": [
        "Prime Video"
      ],
      "competitors": [
        {
          "abbreviation": "BUF",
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
          "short_display_name": "Bills",
          "team_id": "2",
          "uid": null,
          "url": "https://www.espn.com/nfl/team/_/name/buf/buffalo-bills",
          "winner": true
        }
      ],
      "event_id": "401872932",
      "name": "Detroit Lions at Buffalo Bills",
      "neutral_site": false,
      "season": {
        "name": "2026",
        "type": 2,
        "year": 2026
      },
      "short_name": "DET @ BUF",
      "start_time": "2026-09-18T00:15Z",
      "status": {
        "category": "final",
        "clock": 0,
        "completed": true,
        "description": "Final",
        "detail": "Final",
        "display_clock": "0:00",
        "id": "3",
        "name": "STATUS_FINAL",
        "period": 4,
        "short_detail": "Final",
        "state": "post"
      },
      "time_valid": true,
      "uid": null,
      "url": "https://www.espn.com/nfl/game/_/gameId/401872932/lions-bills",
      "venue": {
        "city": "Orchard Park",
        "country": "USA",
        "id": null,
        "indoor": null,
        "name": "Highmark Stadium",
        "state": "NY"
      },
      "week": 2
    }
  ],
  "observed_at_ms": 1790018169804,
  "record": [
    {
      "description": null,
      "stats": [
        {
          "name": "OTLosses",
          "value": 0
        }
      ],
      "summary": "2-0",
      "type": "total"
    }
  ],
  "sport": "football",
  "standing_summary": "1st in AFC East",
  "team": {
    "abbreviation": "BUF",
    "color": "00338d",
    "display_name": "Buffalo Bills",
    "is_active": true,
    "location": "Buffalo",
    "logo": "https://a.espncdn.com/i/teamlogos/nfl/500/buf.png",
    "name": "Bills",
    "nickname": "Bills",
    "short_display_name": "Bills",
    "slug": "buffalo-bills",
    "team_id": "2",
    "uid": "s:20~l:28~t:2",
    "url": "https://www.espn.com/nfl/team/_/name/buf/buffalo-bills"
  },
  "venue": {
    "city": "Orchard Park",
    "country": "USA",
    "id": "11938",
    "indoor": false,
    "name": "Highmark Stadium",
    "state": "NY"
  }
}
```

### Notes

- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/team.json`](../../../catalog/models/espn/team.json) · Store page: https://www.sandbase.ai/model/espn/team
