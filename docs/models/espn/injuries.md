# ESPN Injuries API: pricing, parameters and code examples

`espn/injuries` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

Check NHL, NFL, NBA, MLB or WNBA injuries (Out, IR, day-to-day, questionable) before a game, for tonight's clubs, fantasy lineups or betting/props research; feed athlete_id to `player`.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/injuries", "league": "mens-college-basketball", "sport": "hockey"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/injuries', {'league': 'mens-college-basketball', 'sport': 'hockey'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/injuries", {
  "league": "mens-college-basketball",
  "sport": "hockey"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/injuries", sandbase.Params{
	"league": "mens-college-basketball",
	"sport": "hockey",
})
```

Same call via the path form: `POST /v1/api/espn/injuries` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `team` | string |  | Only these teams: one or more ESPN team ids (e.g. 29) or abbreviations (e.g. CBJ, LAL), comma-separated, from `teams`. Common abbreviations ESPN does not use also resolve: NBA WAS to WSH, NYK to NY, GSW to GS, UTA to…  |
| `sport` | string | yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$.  |
| `league` | string | yes | ESPN league slug within the sport: nba, wnba, nfl, mlb, nhl, college-football (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$.  |
| `status` | string |  | Only players with this status, matched case- and punctuation-insensitively against the status, its abbreviation and its code: e.g. Out, day-to-day, DD, Questionable, IR.  |

## Details

NFL, NBA, WNBA, MLB, NHL and college football injury report (who is out, injured reserve, day-to-day, questionable) from `site.api.espn.com/apis/site/v2/sports/{sport}/{league}/injuries` (one keyless request): every team ESPN lists with its injured players, each with athlete_id, name, position, status (Out, Day-To-Day, Questionable, Injured Reserve, IL...), note date, short and long comment, injury type and details when ESPN gives them, and the ESPN player URL, plus the feed timestamp. ESPN omits teams with no injuries from the report (e.g. NHL: 31 of 32 clubs listed), so pass `team` (one or more ESPN team ids or abbreviations, comma-separated, e.g. `MIN,CAR,CBJ` for tonight's clubs): each named team is always returned, a healthy one with an empty list, `count: 0` and a note (one extra request resolves the names against the league's team list; an unknown team is `not_found`). Common abbreviations ESPN does not use resolve for the NBA (WAS, NYK, GSW, UTA, SAS, NOP) and the NFL (WAS, JAC). `status` filters players. Verified for basketball/nba, basketball/wnba, football/nfl, baseball/mlb, hockey/nhl and football/college-football; a league with no listed injuries (offseason, or one ESPN does not report, e.g. soccer) is an empty `teams` list with a `note`. An unknown sport/league, or a league ESPN keeps no injury report for (racing, golf, MMA), is `not_found`.

### When to use

Check NHL, NFL, NBA, MLB or WNBA injuries (Out, IR, day-to-day, questionable) before a game, for tonight's clubs, fantasy lineups or betting/props research; feed athlete_id to `player`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/injuries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "mens-college-basketball", "sport": "hockey"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `league` | string | Yes | ESPN league slug within the sport: nba, wnba, nfl, mlb, nhl, college-football (from `leagues`). Pattern: ^[a-z0-9][a-z0-9._-]*$. |
| `sport` | string | Yes | ESPN sport slug, e.g. football, soccer, basketball, baseball, hockey (from `leagues` without `sport`). Pattern: ^[a-z][a-z0-9-]*$. |
| `status` | string | No | Only players with this status, matched case- and punctuation-insensitively against the status, its abbreviation and its code: e.g. Out, day-to-day, DD, Questionable, IR. |
| `team` | string | No | Only these teams: one or more ESPN team ids (e.g. 29) or abbreviations (e.g. CBJ, LAL), comma-separated, from `teams`. Common abbreviations ESPN does not use also resolve: NBA WAS to WSH, NYK to NY, GSW to GS, UTA to UTAH, SAS to SA, NOP to NO; NFL WAS to WSH and JAC to JAX. Every named team is returned, with an empty list when ESPN lists no injuries for it. Pattern: ^[A-Za-z0-9]{1,10}(\s*,\s*[A-Za-z0-9]{1,10}){0,39}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "alexandria": [
    {
      "alexandriaId": "7a2b8680c6886ac6e4702bfc5fad8d0a011633b785b3f610b128182503930087",
      "capability": "sports-data/injuries",
      "error": {
        "code": "not_found",
        "message": "The workflow could not find that resource.",
        "status": 404
      },
      "feedbackRef": "abhNomMVAuH",
      "feedbackToken": "v1.WyI3YTJiODY4MGM2ODg2YWM2ZTQ3MDJiZmM1ZmFkOGQwYTAxMTYzM2I3ODViM2Y2MTBiMTI4MTgyNTAzOTMwMDg3IiwiZXNwbi1jb20iLCJzcG9ydHMtZGF0YS9pbmp1cmllcyIsMTc5NzE1MDU0Ml0.3C...",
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
      "providerRequestId": "6e84d080-6273-44ab-91a8-5d92e4662aa4",
      "workflowRunId": "6e84d080-6273-44ab-91a8-5d92e4662aa4"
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
Machine-readable: [`catalog/models/espn/injuries.json`](../../../catalog/models/espn/injuries.json) · Store page: https://www.sandbase.ai/model/espn/injuries
