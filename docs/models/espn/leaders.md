# ESPN Leaders API: pricing, parameters and code examples

`espn/leaders` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Find a football (soccer) league's top scorers or assist leaders (Torjäger, Golden Boot race) for the current or a past season; feed athlete_id to `player_season_stats`.

## Pricing

- **$0.01 per call** (USD)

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

Returns football (soccer) league statistical leaders, specifically ranking top goal scorers and assist leaders up to 50 players per category. It requires a valid soccer league slug, such as 'eng.1' or 'esp.1', and optionally accepts a season start year and a result limit.

### Use cases

- Track the Golden Boot and top scorer rankings across European soccer leagues.
- Monitor top assist providers for a specific soccer season.
- Retrieve athlete IDs for league leaders to look up detailed individual statistics.
- Display current or historical offensive leaderboards for a domestic cup or league.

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

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "ebe09981c9b8c89a958df1e0ab14096350b73db22602c365cffb3be331a40e93",
      "capability": "sports-data/leaders",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "a8zpKBqT6y2",
      "feedbackToken": "v1.WyJlYmUwOTk4MWM5YjhjODlhOTU4ZGYxZTBhYjE0MDk2MzUwYjczZGIyMjYwMmMzNjVjZmZiM2JlMzMxYTQwZTkzIiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9sZWFkZXJzIiwxNzk3MTUwNTQzXQ.2mC...",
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
      "providerRequestId": "f59ccdaf-f55e-421e-baaa-438f6efbf013",
      "workflowRunId": "f59ccdaf-f55e-421e-baaa-438f6efbf013"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique execution identifier for the data retrieval request. |
| `alexandria[].capability` | The specific capability invoked, indicating the data category handled. |
| `alexandria[].error.code` | Error classification code, such as 'not_found' when a league or season lacks data. |
| `alexandria[].error.message` | Text explanation describing why the data operation failed or was not found. |
| `alexandria[].error.status` | HTTP status code associated with the outcome, such as 404 for missing resources. |
| `alexandria[].provider` | Identifier of the data source provider that processed the query. |
| `alexandria[].workflowRunId` | Unique trace identifier assigned to the workflow execution run. |

### Notes

- Only soccer competitions are supported; passing a non-soccer slug or requesting an unsupported season results in a `not_found` error.
- The `limit` parameter defines how many leaders are retained per category, defaulting to 20 with a maximum of 50.
- Omitting `season` defaults to the current season, which can be combined with [espn/leagues](/apis/espn/leagues) to find valid league slugs.
- Leader athlete IDs can be passed directly to [espn/player-season-stats](/apis/espn/player-season-stats) to review deeper individual player metrics.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/leaders.json`](../../../catalog/models/espn/leaders.json) · Store page: https://www.sandbase.ai/model/espn/leaders
