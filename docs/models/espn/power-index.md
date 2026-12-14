# ESPN Power Index API: pricing, parameters and code examples

`espn/power-index` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Read ESPN's BPI/FPI rating, projected record, projected tournament seed/S-curve position, playoff and title probabilities for a league or one team; the quantitative 'how good / how likely' question `team` and…

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/power-index", "league": "mens-college-basketball", "sport": "basketball"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/power-index', {'league': 'mens-college-basketball', 'sport': 'basketball'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/power-index", {
  "league": "mens-college-basketball",
  "sport": "basketball"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/power-index", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "basketball",
})
```

Same call via the path form: `POST /v1/api/espn/power-index` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | 1-based page; `next_page` in the output and the continuation cursor name the next one.  |
| `sort` | string |  | `category.stat:direction`, e.g. `tournament.chancencaachampion:desc`, `resume.projectedtournamentorder:asc`, `fpi.probmakeplayoffs:desc`. Default: ESPN's rating descending. Pattern: ^[a-z0-9]+\.[a-z0-9]+:(asc\|desc)$.  |
| `limit` | number |  | Teams per page (default 50; 400 returns all 365 D-I teams in one page, ~2 MB upstream).  |
| `sport` | string | yes | ESPN sport slug: basketball, football (from `leagues`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug with a power index: mens-college-basketball (BPI), college-football or nfl (FPI). Others answer `not_found`. Pattern: ^[a-z0-9][a-z0-9._-]*$.  |
| `season` | number |  | ESPN season year: the year the season ends for basketball (2026-27 = 2027), the calendar year for football. Default: ESPN's current season.  |
| `team_id` | string |  | Return only this team's row (ESPN team id, e.g. USC 30, Duke 150). Reads the whole league in one page; cannot be combined with `page` or `limit`; `not_found` when the team is not in the index (or not in `conference`).…  |
| `conference` | string |  | ESPN group id to filter on (Big Ten 7, SEC 23, ACC 2, Big 12 8, Big East 4; from `team.group.id`, `standings` groups or this function's `teams[].group.id`). Default: the whole league (D-I 50, FBS 80, NFL 9). Pattern:…  |

## Details

The ESPN Power Index API returns quantitative team performance metrics, including predictive power ratings, strength of record, projected seeds, and simulation probabilities. It requires the `sport` and `league` parameters, with support for men's college basketball, college football, and the NFL. Optional parameters allow filtering by conference, targeting a single team, sorting by specific metrics, or paginating through the league table.

### Use cases

- Retrieve Division I men's basketball BPI ratings and strength of record (SOR) rankings across the nation.
- Evaluate projected NCAA tournament seeding and S-curve positions for an individual basketball program.
- Inspect college football and NFL playoff or conference title probabilities using FPI projections.
- Filter team power ratings and predictive rankings by specific conference identifiers.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/power-index" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "basketball"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `conference` | string | No | ESPN group id to filter on (Big Ten 7, SEC 23, ACC 2, Big 12 8, Big East 4; from `team.group.id`, `standings` groups or this function's `teams[].group.id`). Default: the whole league (D-I 50, FBS 80, NFL 9). Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN league slug with a power index: mens-college-basketball (BPI), college-football or nfl (FPI). Others answer `not_found`. Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `limit` | number | No | Teams per page (default 50; 400 returns all 365 D-I teams in one page, ~2 MB upstream). |
| `page` | number | No | 1-based page; `next_page` in the output and the continuation cursor name the next one. |
| `season` | number | No | ESPN season year: the year the season ends for basketball (2026-27 = 2027), the calendar year for football. Default: ESPN's current season. |
| `sort` | string | No | `category.stat:direction`, e.g. `tournament.chancencaachampion:desc`, `resume.projectedtournamentorder:asc`, `fpi.probmakeplayoffs:desc`. Default: ESPN's rating descending. Pattern: ^[a-z0-9]+\.[a-z0-9]+:(asc/desc)$. |
| `sport` | string | Yes | ESPN sport slug: basketball, football (from `leagues`). Pattern: ^[a-z][a-z0-9-]*$. |
| `team_id` | string | No | Return only this team's row (ESPN team id, e.g. USC 30, Duke 150). Reads the whole league in one page; cannot be combined with `page` or `limit`; `not_found` when the team is not in the index (or not in `conference`). Pattern: ^[0-9]+$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "categories": [
    {
      "columns": [
        {
          "description": "Basketball Power Index measures a team's true strength going forward; expected point margin per 70 possessions vs an average opponent on a neutral court. BPI...",
          "display_name": "BPI",
          "name": "bpi"
        }
      ],
      "display_name": "BPI",
      "name": "bpi"
    }
  ],
  "conference": "50",
  "current_season": {
    "display_name": "2026-27",
    "end_date": "2027-04-07T06:59:00.000+00:00",
    "start_date": "2026-07-13T07:00:00.000+00:00",
    "type_id": 2,
    "type_name": "Regular Season",
    "year": 2027
  },
  "last_updated": "2026-12-14T09:08Z",
  "league": "mens-college-basketball",
  "next_page": 2,
  "observed_at_ms": 1797262454410,
  "pagination": {
    "count": 365,
    "limit": 50,
    "page": 1,
    "pages": 8
  },
  "requested_season": {
    "display_name": "2026-27",
    "end_date": "2027-04-07T06:59:00.000+00:00",
    "start_date": "2026-07-13T07:00:00.000+00:00",
    "type_id": 2,
    "type_name": "Regular Season",
    "year": 2027
  },
  "sort": {
    "direction": "desc",
    "stat": "bpi.bpi"
  },
  "sport": "basketball",
  "teams": [
    {
      "abbreviation": "ILL",
      "categories": [
        {
          "display_name": "BPI",
          "name": "bpi",
          "stats": [
            {
              "display": "28.4",
              "display_name": "BPI",
              "name": "bpi",
              "rank": "1st",
              "value": 28.3701
            }
          ]
        }
      ],
      "display_name": "Illinois Fighting Illini",
      "group": {
        "abbreviation": "big10",
        "id": "7",
        "is_conference": true,
        "name": "Big Ten Conference",
        "parent_id": "50",
        "short_name": "Big Ten"
      },
      "name": "Fighting Illini",
      "nickname": "Illinois",
      "polls": [
        {
          "current": 2,
          "name": "AP Top 25",
          "points": 1420,
          "previous": 4,
          "short_name": "AP Poll",
          "type": "ap"
        }
      ],
      "rank": 1,
      "rank_display": "1",
      "short_display_name": "Illinois",
      "slug": "illinois-fighting-illini",
      "team_id": "356",
      "uid": "s:40~l:41~t:356",
      "url": "https://www.espn.com/mens-college-basketball/team/_/id/356/illinois-fighting-illini"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `categories[].columns[].name` | Identifier code for a metric column, such as bpi, sorrank, or projectedtournamentseed. |
| `teams[].team_id` | Unique ESPN identifier string for the team. |
| `teams[].display_name` | Full team name, including school or city name and mascot. |
| `teams[].rank` | Overall ranking integer for the team under the applied sorting metric. |
| `teams[].categories[].stats[].value` | Numeric value or null representation for the specific rating, rank, or probability metric. |
| `teams[].group.name` | Full display name of the conference or division to which the team belongs. |
| `teams[].polls[].current` | Current numeric rank of the team in human polls such as the AP Top 25 or Coaches Poll. |
| `pagination.count` | Total count of teams matching the requested league and conference parameters. |

### Notes

- Supported league slugs are restricted to `mens-college-basketball` (BPI), `college-football` (FPI), and `nfl` (FPI); unsupported leagues return a `not_found` status.
- The `team_id` parameter returns a single team's data but cannot be combined with `page` or `limit` parameters.
- Men's college basketball `tournament` category metrics (such as seed, region, and round probabilities) remain null until Selection Sunday.
- For basic team rosters, records, and metadata, use [espn/team](/apis/espn/team).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/power-index.json`](../../../catalog/models/espn/power-index.json) · Store page: https://www.sandbase.ai/model/espn/power-index
