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
  -d '{"model": "espn/power-index", "league": "not_found", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/power-index', {'league': 'not_found', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/power-index", {
  "league": "not_found",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/power-index", sandbase.Params{
	"league": "not_found",
	"sport": "hockey",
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

ESPN's power index (BPI for men's college basketball, FPI for college football and the NFL) from `site.web.api.espn.com/apis/fitt/v3/sports/{sport}/{league}/powerindex`: ratings, projected records, strength of schedule and ESPN's simulation probabilities, one row per team, columns driven by the response's own glossary (`categories[].columns`). Men's college basketball exposes `bpi` (rating, rank, projected W-L, chance to win the conference), `resume` (SOR rank, projected NCAA tournament seed and S-curve position once the season is under way) and `tournament` (seed, region, chance to reach each round and win the title; populated from Selection Sunday on, `null` before). Football exposes `probmakeplayoffs`, `probwinconf`, `probwintitle` etc. ESPN posts no direct 'chance to make the NCAA tournament' column for basketball: `resume.projectedtournamentseed` / `projectedtournamentorder` (null = outside ESPN's projected field) is the closest signal. Supports page/limit, a `conference` group filter, ESPN sort keys and a one-team lookup by `team_id`. Unsupported leagues (womens-college-basketball, nba, ...) are `not_found`.

### When to use

Read ESPN's BPI/FPI rating, projected record, projected tournament seed/S-curve position, playoff and title probabilities for a league or one team; the quantitative 'how good / how likely' question `team` and `standings` cannot answer.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/power-index" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "not_found", "sport": "hockey"}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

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
  "last_updated": "2026-11-17T09:08Z",
  "league": "mens-college-basketball",
  "next_page": null,
  "observed_at_ms": 1794927212418,
  "pagination": {
    "count": 365,
    "limit": 400,
    "page": 1,
    "pages": 1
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
      "abbreviation": "USC",
      "categories": [
        {
          "display_name": "BPI",
          "name": "bpi",
          "stats": [
            {
              "display": "14.8",
              "display_name": "BPI",
              "name": "bpi",
              "rank": "23rd",
              "value": 14.8158
            }
          ]
        }
      ],
      "display_name": "USC Trojans",
      "group": {
        "abbreviation": "big10",
        "id": "7",
        "is_conference": true,
        "name": "Big Ten Conference",
        "parent_id": "50",
        "short_name": "Big Ten"
      },
      "name": "Trojans",
      "nickname": "USC",
      "polls": [
        {
          "current": 18,
          "name": "AP Top 25",
          "points": 341,
          "previous": 21,
          "short_name": "AP Poll",
          "type": "ap"
        }
      ],
      "rank": 23,
      "rank_display": "23",
      "short_display_name": "USC",
      "slug": "usc-trojans",
      "team_id": "30",
      "uid": "s:40~l:41~t:30",
      "url": "https://www.espn.com/mens-college-basketball/team/_/id/30/usc-trojans"
    }
  ]
}
```

### Notes

- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/power-index.json`](../../../catalog/models/espn/power-index.json) · Store page: https://www.sandbase.ai/model/espn/power-index
