# ESPN Boxscore API: pricing, parameters and code examples

`espn/boxscore` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Get player-level box score stats for a game (shots on goal, passing/rushing/receiving yards, points, rebounds, strikeouts, saves) to audit props or bets, plus per-period scoring; find the event_id with scoreboard or…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/boxscore", "event_id": "401892533", "league": "mens-college-basketball", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/boxscore', {'event_id': '401892533', 'league': 'mens-college-basketball', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/boxscore", {
  "event_id": "401892533",
  "league": "mens-college-basketball",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/boxscore", sandbase.Params{
	"event_id": "401892533",
	"league": "mens-college-basketball",
	"sport": "hockey",
})
```

Same call via the path form: `POST /v1/api/espn/boxscore` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug, e.g. football, hockey, basketball, baseball, soccer (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, nhl, nba, mlb, wnba, college-football; football (soccer): eng.1, ger.1, ger.2, ger.dfb_pokal, aut.1, esp.1, ita.1, fra.1, ned.1, usa.1, usa.nwsl, uefa.champions (from…  |
| `event_id` | string | yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$.  |

## Details

This API retrieves player-level box scores, per-period linescores, and team leaders for a specified sporting event. It requires the numeric event ID along with the sport and league slug identifiers. Data includes comprehensive player statistics categorized by sport, such as passing, rushing, shots on goal, points, and pitching lines.

### Use cases

- Auditing sports betting props against official player game stats such as shots on goal, points, or rebounds.
- Tracking per-period linescores and final match outcomes across supported leagues.
- Displaying categorized roster statistics such as soccer goalkeeping or baseball pitching breakdowns for completed games.
- Identifying game leaders in major statistical categories like passing yards, scoring, or assists.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/boxscore" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": "401892533", "league": "mens-college-basketball", "sport": "hockey"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | string | Yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, nhl, nba, mlb, wnba, college-football; football (soccer): eng.1, ger.1, ger.2, ger.dfb_pokal, aut.1, esp.1, ita.1, fra.1, ned.1, usa.1, usa.nwsl, uefa.champions (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, hockey, basketball, baseball, soccer (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "c2ff450ba5dbfa16ddd9c7012fa8501008a5c6241a1b81ba5abe37e1fa306cdf",
      "capability": "sports-data/boxscore",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "amlpKy64-W9",
      "feedbackToken": "v1.WyJjMmZmNDUwYmE1ZGJmYTE2ZGRkOWM3MDEyZmE4NTAxMDA4YTVjNjI0MWExYjgxYmE1YWJlMzdlMWZhMzA2Y2RmIiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9ib3hzY29yZSIsMTc5NzE1MDU0MV0.__...",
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
      "providerRequestId": "4279d23b-3a62-478b-86b6-a48f085fb8b6",
      "workflowRunId": "4279d23b-3a62-478b-86b6-a48f085fb8b6"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique hex-encoded execution identifier generated for the API request attempt. |
| `alexandria[].capability` | Identifier of the specific data retrieval capability executed, here set to 'sports-data/boxscore'. |
| `alexandria[].error.code` | Machine-readable status string indicating the error outcome, such as 'not_found' when the event does not match the sport or league. |
| `alexandria[].error.message` | Human-readable plain English description explaining the cause of the query failure. |
| `alexandria[].error.status` | HTTP status code equivalent representing the error response, such as 404. |
| `alexandria[].provider` | Name identifier of the data provider source fulfilling the request. |
| `alexandria[].workflowRunId` | UUID assigned to track and correlate the workflow execution run. |

### Notes

- The `event_id` must consist solely of digits matching regular expression `^[0-9]+$`, and can be obtained from [espn/team-schedule](/apis/espn/team-schedule).
- If the `sport`, `league`, or `event_id` do not match, or if an event belongs to a different league, the endpoint returns an error object with code `not_found` and status 404.
- Valid league and sport slugs must be matched accurately; refer to [espn/leagues](/apis/espn/leagues) to verify supported combinations.
- Scheduled games that have not yet started return empty team arrays with notes rather than player box score rows.
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/boxscore.json`](../../../catalog/models/espn/boxscore.json) · Store page: https://www.sandbase.ai/model/espn/boxscore
