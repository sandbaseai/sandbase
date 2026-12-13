# ESPN Player API: pricing, parameters and code examples

`espn/player` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read a player's bio and season-by-season statistics after finding the athlete_id in roster or search.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/player", "athlete_id": "5080172", "league": "mens-college-basketball", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/player', {'athlete_id': '5080172', 'league': 'mens-college-basketball', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/player", {
  "athlete_id": "5080172",
  "league": "mens-college-basketball",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/player", sandbase.Params{
	"athlete_id": "5080172",
	"league": "mens-college-basketball",
	"sport": "hockey",
})
```

Same call via the path form: `POST /v1/api/espn/player` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `athlete_id` | string | yes | ESPN athlete id (from roster / search / boxscore / event key plays; the number in an espn.com player URL). Not an MLB.com/MLBAM, Baseball-Reference or other site's id. Pattern: ^[0-9]+$.  |
| `include_statistics` | boolean |  | Include statistics.  |

## Details

The ESPN Player API retrieves an athlete's public profile information, including biographical details, current team, position, and status. It can also return career statistics broken down by season when requested. Calls require the athlete's ESPN-specific ID alongside valid sport and league slugs.

### Use cases

- Displaying biographical summaries and career stat tables on player detail pages.
- Verifying an athlete's physical metrics, draft status, and collegiate background.
- Checking current roster status and team affiliations after extracting an ID from game data.
- Pulling historical career totals across seasons for multi-sport fantasy sports applications.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/player" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"athlete_id": "5080172", "league": "mens-college-basketball", "sport": "hockey"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `athlete_id` | string | Yes | ESPN athlete id (from roster / search / boxscore / event key plays; the number in an espn.com player URL). Not an MLB.com/MLBAM, Baseball-Reference or other site's id. Pattern: ^[0-9]+$. |
| `include_statistics` | boolean | No | Include statistics. |
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "b27e1526516448d3e7854bd05e14cdca518a4173451517317a2009748fd77f97",
      "capability": "sports-data/player",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "ahACW5wBvM0",
      "feedbackToken": "v1.WyJiMjdlMTUyNjUxNjQ0OGQzZTc4NTRiZDA1ZTE0Y2RjYTUxOGE0MTczNDUxNTE3MzE3YTIwMDk3NDhmZDc3Zjk3IiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9wbGF5ZXIiLDE3OTcxNTA1NDNd.hcbi8...",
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
      "providerRequestId": "fab459ea-cf74-4559-a2b5-51c384422594",
      "workflowRunId": "fab459ea-cf74-4559-a2b5-51c384422594"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique internal identifier for the execution record of this capability request. |
| `alexandria[].capability` | The specific capability invoked, here set to 'sports-data/player'. |
| `alexandria[].error.code` | Machine-readable status string for the error, such as 'not_found'. |
| `alexandria[].error.message` | Human-readable description explaining why the player request failed. |
| `alexandria[].error.status` | HTTP-style status code representing the outcome of the request, such as 404. |
| `alexandria[].provider` | The upstream data provider identifier, here 'espn-com'. |
| `alexandria[].workflowRunId` | Unique UUID assigned to track the execution of this specific workflow run. |

### Notes

- The `athlete_id` must be an ESPN numeric ID; IDs from MLBAM or Baseball-Reference are not supported and will return a `not_found` error.
- If an athlete cannot be found or their statistics page does not exist, `error` fields are populated with a 404 status code.
- Retrieve valid athlete IDs and roster listings from [espn/roster](/apis/espn/roster) or match game performers using [espn/boxscore](/apis/espn/boxscore).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/player.json`](../../../catalog/models/espn/player.json) · Store page: https://www.sandbase.ai/model/espn/player
