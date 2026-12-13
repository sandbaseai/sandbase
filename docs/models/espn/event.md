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

One event's summary from `site.api.espn.com/apis/site/v2/sports/{sport}/{league}/summary?event=`: header (status, start time, competitors, scores, records), venue, attendance, officials, team box-score statistics as ESPN labels them, scoring/key plays (NFL `scoringPlays`; football (soccer) `keyEvents`: goals and penalties with `scorer` then `assist`, cards, substitutions with `on` then `off`, half-time and full-time, ESPN's text kept; the untyped match details when ESPN sends no key events) and the recap headline. Per-player box scores and per-period linescores are the `boxscore` function. When ESPN publishes a final score but all-zero team statistics and no match details (some women's competitions, e.g. Liga MX Femenil), `team_statistics[].statistics` is null and `team_statistics_note`/`key_plays_note` say the data is unavailable rather than zero. ESPN does not validate the league path, so an event that belongs to another league is `not_found` rather than mislabeled. For football (soccer) `form` gives each club's last five matches (oldest first, any competition incl. cups, UEFA and friendlies, scored from that club's side) and `head_to_head` ESPN's previous meetings of the two clubs (newest first) with its series summary; both are omitted when ESPN sends none (seen for a DFB-Pokal tie). An unknown event_id is `not_found`.

### When to use

Read a specific game/match (status, score, team statistics, goals with scorers and assists, cards, substitutions, recent form, head-to-head) after finding its event_id in scoreboard or team_schedule; use `boxscore` for player stat lines.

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

### Notes

- Data comes from ESPN through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/event.json`](../../../catalog/models/espn/event.json) · Store page: https://www.sandbase.ai/model/espn/event
