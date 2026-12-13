# ESPN Event API: pricing, parameters and code examples

`espn/event` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Read a specific game/match (status, score, team statistics, goals with scorers and assists, cards, substitutions, recent form, head-to-head) after finding its event_id in scoreboard or team_schedule; use `boxscore` for…

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/event", "event_id": "401892533", "league": "mens-college-basketball", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/event', {'event_id': '401892533', 'league': 'mens-college-basketball', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/event", {
  "event_id": "401892533",
  "league": "mens-college-basketball",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/event", sandbase.Params{
	"event_id": "401892533",
	"league": "mens-college-basketball",
	"sport": "hockey",
})
```

Same call via the path form: `POST /v1/api/espn/event` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1…  |
| `event_id` | string | yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$.  |

## Details

The ESPN Event API retrieves a detailed summary of a single sporting event, including scores, status, venue details, team box-score statistics, key scoring plays, and historical matchup records. It requires an `event_id`, the `sport` slug, and the associated `league` slug. For granular per-player stat lines and quarter-by-quarter linescores, use the [espn/boxscore](/apis/espn/boxscore) endpoint instead.

### Use cases

- Display real-time match scores and status updates on a live game summary page.
- Show scoring summaries and timeline events such as soccer goals, cards, and substitutions.
- Review team-level statistics and attendance figures following the conclusion of a game.
- Evaluate recent five-match form and head-to-head records ahead of an upcoming fixture.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/event" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"event_id": "401892533", "league": "mens-college-basketball", "sport": "hockey"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `event_id` | string | Yes | ESPN event id (from scoreboard / team_schedule / search). Pattern: ^[0-9]+$. |
| `league` | string | Yes | ESPN league slug within the sport, e.g. nfl, college-football, nba, mlb, nhl; football (soccer): eng.1 Premier League, ger.1 Bundesliga, ger.2 2. Bundesliga, ger.dfb_pokal DFB-Pokal, aut.1 Austrian Bundesliga, esp.1 LALIGA, ita.1 Serie A, fra.1 Ligue 1, ned.1 Eredivisie, por.1 Primeira Liga, usa.1 MLS, mex.1 Liga MX, uefa.champions, uefa.europa, uefa.europa.conf, fifa.world (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "378028dbd55a4d82081e24f18cca5dd0a20670eb70a60ca3bbc84f383e56bf3c",
      "capability": "sports-data/event",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "aeWQekYf_YV",
      "feedbackToken": "v1.WyIzNzgwMjhkYmQ1NWE0ZDgyMDgxZTI0ZjE4Y2NhNWRkMGEyMDY3MGViNzBhNjBjYTNiYmM4NGYzODNlNTZiZjNjIiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9ldmVudCIsMTc5NzE1MDU0MV0.H37thR...",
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
      "providerRequestId": "bf5021d1-7a79-4eaf-9e9a-c648c328172c",
      "workflowRunId": "bf5021d1-7a79-4eaf-9e9a-c648c328172c"
    }
  ],
  "creditsCost": 0
}
```

### Response fields

| Field | Meaning |
|---|---|
| `alexandria[].alexandriaId` | Unique execution identifier generated for the requested data retrieval operation. |
| `alexandria[].capability` | The internal capability identifier handling the request, such as `sports-data/event`. |
| `alexandria[].error.code` | Error classification string returned when the event lookup fails, such as `not_found`. |
| `alexandria[].error.message` | Human-readable description explaining why the event request failed. |
| `alexandria[].error.status` | HTTP status code corresponding to the error outcome, such as 404. |
| `alexandria[].provider` | The upstream source providing the underlying data response, represented as `espn-com`. |
| `alexandria[].providerRequestId` | Unique tracing ID assigned to the upstream provider lookup. |

### Notes

- The `event_id` must consist solely of digits, and pairs must accurately match the target `sport` and `league`; mismatched combinations result in a 404 `not_found` response.
- For events where detailed in-game tracking is unsupported, `team_statistics[].statistics` will return null rather than zero values, annotated by `team_statistics_note`.
- Player-level statistical breakdowns and period linescores are not included in this endpoint; use [espn/boxscore](/apis/espn/boxscore) to retrieve them.
- Football (soccer) `form` lists each team's last five matches in chronological order (oldest first), while `head_to_head` lists past encounters in reverse chronological order (newest first).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/event.json`](../../../catalog/models/espn/event.json) · Store page: https://www.sandbase.ai/model/espn/event
