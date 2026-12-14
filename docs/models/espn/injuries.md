# ESPN Injuries API: pricing, parameters and code examples

`espn/injuries` · data API · ESPN · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Check NHL, NFL, NBA, MLB or WNBA injuries (Out, IR, day-to-day, questionable) before a game, for tonight's clubs, fantasy lineups or betting/props research; feed athlete_id to `player`.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "espn/injuries", "league": "nba", "sport": "basketball"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('espn/injuries', {'league': 'nba', 'sport': 'basketball'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("espn/injuries", {
  "league": "nba",
  "sport": "basketball"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "espn/injuries", sandbase.Params{
	"league": "nba",
	"sport": "basketball",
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

Returns current injury reports grouped by team for major sports leagues, including player injury statuses, descriptions, and expected return timelines. It requires the target sport and league slugs, with optional filters for specific team identifiers and injury status types.

### Use cases

- Verify player availability and status designations before setting fantasy sports lineups.
- Evaluate roster health and lineup changes for sports betting and player proposition analysis.
- Track expected return dates and medical updates for injured athletes across a league.
- Monitor active injury counts for opposing teams ahead of upcoming scheduled matchups.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/espn/injuries" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"league": "nba", "sport": "basketball"}'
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
  "feed_timestamp": "2026-12-14T15:33:59Z",
  "league": "nba",
  "note": null,
  "observed_at_ms": 1797262445597,
  "player_count": 96,
  "season": {
    "display_name": "2026-27",
    "name": "Regular Season",
    "type": 2,
    "year": 2027
  },
  "sport": "basketball",
  "status_filter": null,
  "team_count": 29,
  "team_filter": null,
  "teams": [
    {
      "abbreviation": "ATL",
      "count": 6,
      "display_name": "Atlanta Hawks",
      "injuries": [
        {
          "athlete_id": "4397020",
          "current_team_id": "1",
          "date": "2026-12-14T00:11Z",
          "details": {
            "detail": "Sprain",
            "fantasy_status": "GTD",
            "location": "Arm",
            "return_date": "2026-12-14",
            "side": "Left"
          },
          "display_name": "Luguentz Dort",
          "first_name": "Luguentz",
          "headshot": "https://a.espncdn.com/i/headshots/nba/players/full/4397020.png",
          "injury_id": "543454",
          "injury_type": "Shoulder",
          "last_name": "Dort",
          "long_comment": "Dort has missed the previous two games due to an AC joint sprain in his left shoulder. On Dec. 7, Atlanta stated he would be re-evaluated in seven to 10 days...",
          "position": "G",
          "position_name": "Guard",
          "short_comment": "Dort (shoulder) is listed as questionable for Monday's game against the Suns.",
          "short_name": "L. Dort",
          "status": "Out",
          "status_abbreviation": "O",
          "status_code": "INJURY_STATUS_OUT",
          "url": "https://www.espn.com/nba/player/_/id/4397020/luguentz-dort"
        }
      ],
      "note": null,
      "slug": "atlanta-hawks",
      "team_id": "1",
      "url": "https://www.espn.com/nba/team/_/name/atl/atlanta-hawks"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `feed_timestamp` | ISO 8601 timestamp indicating when the injury report feed was generated. |
| `player_count` | Total count of injured players across all returned teams. |
| `teams[].team_id` | Unique ESPN identifier string for the team. |
| `teams[].count` | Number of players currently listed on the injury report for this team. |
| `teams[].injuries[].athlete_id` | Unique ESPN identifier string for the injured athlete. |
| `teams[].injuries[].status` | Current playing status designation, such as Out, Day-To-Day, or Questionable. |
| `teams[].injuries[].details.return_date` | Target return date for the athlete formatted as YYYY-MM-DD. |
| `teams[].injuries[].injury_type` | Body part affected or general reason for the absence, such as Shoulder, Ankle, or Rest. |
| `teams[].injuries[].short_comment` | Brief summary of the injury report and game availability status. |

### Notes

- Supported combinations include basketball/nba, basketball/wnba, football/nfl, baseball/mlb, hockey/nhl, and football/college-football; unsupported leagues or off-season periods return an empty list or not_found.
- Teams with no injuries are excluded by default, but querying specific teams via the team parameter guarantees they appear in the output with an empty injury list and a count of 0.
- You can use the returned athlete_id to look up detailed player profiles and career stats via [espn/player](/apis/espn/player) or check full club details with [espn/team](/apis/espn/team).
- Data comes from ESPN and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/espn/injuries.json`](../../../catalog/models/espn/injuries.json) · Store page: https://www.sandbase.ai/model/espn/injuries
