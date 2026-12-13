# ESPN Power Index API: pricing, parameters and code examples

`espn/power-index` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read ESPN's BPI/FPI rating, projected record, projected tournament seed/S-curve position, playoff and title probabilities for a league or one team; the quantitative 'how good / how likely' question `team` and…

## Pricing

- **$0.01 per call** (USD)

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

The ESPN Power Index API returns quantitative team ratings, projected records, strength-of-schedule metrics, and simulation probabilities such as BPI for college basketball or FPI for football. Requests require a valid sport and league slug, with optional parameters for filtering by conference, selecting a specific team, specifying a season, or sorting results. Unsupported combinations or leagues return a 404 not_found error status.

### Use cases

- Retrieve men's college basketball BPI ratings and projected tournament seedings for all Division I teams.
- Fetch college football FPI metrics to evaluate playoff and conference championship probabilities.
- Look up projected regular-season win-loss totals and strength-of-schedule rankings for a single team using its team ID.
- Rank NFL teams by their probability of making the playoffs or winning their division.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "82aa770639e0e4d268224a361c89e74e960ebcaed9c246fdd0bec5eb836ba0ef",
      "capability": "sports-data/power_index",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "awCoiXtBY_W",
      "feedbackToken": "v1.WyI4MmFhNzcwNjM5ZTBlNGQyNjgyMjRhMzYxYzg5ZTc0ZTk2MGViY2FlZDljMjQ2ZmRkMGJlYzVlYjgzNmJhMGVmIiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9wb3dlcl9pbmRleCIsMTc5NzE1MDU0NF...",
      "nextStep": {
        "ifNotFound": {
          "call": {
            "capability": "report-missing-data",
            "options": {
              "need": "<exactly what data you needed>",
              "tried": [
                {
                  "input": "<exactly what you asked it>",
                  "outcome": "<what came back, or how it failed>",
                  "used": "<what you used>"
                }
              ]
            },
            "provider": "firecrawl"
          },
          "note": "If you have already tried everything you could to find this data and still could not find it, you can report it with firecrawl/report-missing-data. It is free."
        }
      },
      "provider": "espn-com",
      "providerRequestId": "ddb7dd6b-2679-4e47-bd9f-3e2132091512",
      "workflowRunId": "ddb7dd6b-2679-4e47-bd9f-3e2132091512"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].capability` | The internal capability name executing the request, such as sports-data/power_index. |
| `alexandria[].error.code` | Short machine-readable error string indicating the failure reason, such as not_found. |
| `alexandria[].error.message` | Human-readable explanation of why the API request failed. |
| `alexandria[].error.status` | HTTP status code corresponding to the error outcome, such as 404. |
| `alexandria[].feedbackToken` | Token used for reporting feedback or errors related to the execution step. |
| `alexandria[].provider` | The upstream provider name supplying the sports data (espn-com). |
| `alexandria[].workflowRunId` | UUID tracking the execution run of the workflow. |
| `creditsCost` | Integer balance cost deducted for running the query, typically 0 on failed lookups. |

### Notes

- Only leagues with active power index systems are supported: 'mens-college-basketball' under 'basketball', and 'college-football' or 'nfl' under 'football'; others return a 404 error.
- You can request specific single-team metrics by passing `team_id`, but it cannot be combined with the `page` or `limit` parameters.
- Sort expressions must follow the format `category.stat:direction` (for example, `fpi.probmakeplayoffs:desc` or `resume.projectedtournamentorder:asc`).
- For basic team metadata and traditional standings rather than predictive simulations, query [espn/team](/apis/espn/team).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/power-index.json`](../../../catalog/models/espn/power-index.json) · Store page: https://www.sandbase.ai/model/espn/power-index
