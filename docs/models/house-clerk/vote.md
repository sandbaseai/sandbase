# House Clerk Vote API: pricing, parameters and code examples

`house-clerk/vote` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

You know the congress, session and roll call number (for example from `votes` or from a clerk.house.gov/Votes/{year}{roll} URL) and want the full result with member positions.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/vote"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/vote', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/vote", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/vote", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/house-clerk/vote` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `url` | string |  | Alternative to congress/session/roll: a clerk.house.gov vote URL such as https://clerk.house.gov/Votes/2025145 or https://clerk.house.gov/evs/2025/roll145.xml ({year}{roll} or {year}/roll{roll}).  |
| `roll` | number |  | Roll call number within the session. Required unless `url` is given.  |
| `party` | string |  | Keep only members of this party as coded by the Clerk (D, R, I).  |
| `state` | string |  | Keep only members from this two-letter state or territory postal code (e.g. NY). Pattern: ^[A-Za-z]{2}$.  |
| `congress` | number |  | Congress number (101 = 1989-1990, 119 = 2025-2026). Required unless `url` is given.  |
| `position` | string |  | Keep only members who voted this way. Yea-and-nay votes use Yea/Nay; recorded votes use Aye/No; the value is matched exactly as the Clerk records it.  |
| `session_param` | number |  | Session of the congress: 1 (odd year) or 2 (even year). Required unless `url` is given.  |

## Details

This API returns complete roll call vote details for a single U.S. House of Representatives vote, including overall outcomes, party breakdowns, and individual member positions. It requires either a combination of congress, session, and roll call number or a direct Clerk of the House vote URL. You can also filter the returned member list by party, state, or recorded position.

### Use cases

- Auditing party loyalty and cross-party voting patterns on specific House legislation.
- Retrieving full roll call records by parsing Clerk of the House vote or XML URLs.
- Filtering vote results to view how a specific state's congressional delegation voted.
- Displaying detailed vote breakdowns and official bill descriptions in legislative dashboards.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/vote" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"congress": 118, "roll": 10, "session_param": 2}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `congress` | number | No | Congress number (101 = 1989-1990, 119 = 2025-2026). Required unless `url` is given. |
| `party` | string | No | Keep only members of this party as coded by the Clerk (D, R, I). |
| `position` | string | No | Keep only members who voted this way. Yea-and-nay votes use Yea/Nay; recorded votes use Aye/No; the value is matched exactly as the Clerk records it. |
| `roll` | number | No | Roll call number within the session. Required unless `url` is given. |
| `session_param` | number | No | Session of the congress: 1 (odd year) or 2 (even year). Required unless `url` is given. |
| `state` | string | No | Keep only members from this two-letter state or territory postal code (e.g. NY). Pattern: ^[A-Za-z]{2}$. |
| `url` | string | No | Alternative to congress/session/roll: a clerk.house.gov vote URL such as https://clerk.house.gov/Votes/2025145 or https://clerk.house.gov/evs/2025/roll145.xml ({year}{roll} or {year}/roll{roll}). |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "amendment_author": null,
  "amendment_num": null,
  "bill_number": "HJRES98",
  "chamber": "U.S. House of Representatives",
  "congress": 118,
  "date": "2024-01-12",
  "date_text": "12-Jan-2024",
  "description": "Providing for congressional disapproval under chapter 8 of title 5, United States Code, of the rule submitted by the National Labor Relations Board relating ...",
  "filters": {
    "party": null,
    "position": null,
    "state": null
  },
  "legis_num": "H J RES 98",
  "majority": "R",
  "member_count": 433,
  "members": [
    {
      "bioguide_id": "A000370",
      "member_url": "https://clerk.house.gov/Members/A000370",
      "name": "Adams",
      "party": "D",
      "role": "legislator",
      "sort_name": "Adams",
      "state": "NC",
      "vote": "Nay"
    }
  ],
  "observed_at_ms": 1797262545897,
  "page_url": "https://clerk.house.gov/Votes/2024010",
  "question": "On Passage",
  "result": "Passed",
  "returned_count": 433,
  "roll": 10,
  "session": 2,
  "source_url": "https://clerk.house.gov/evs/2024/roll010.xml",
  "time": "10:46 AM",
  "time_etz": "10:46",
  "totals": {
    "nay": 177,
    "not_voting": 50,
    "present": 0,
    "yea": 206
  },
  "totals_by_party": [
    {
      "nay": 0,
      "not_voting": 22,
      "party": "Republican",
      "present": 0,
      "yea": 198
    }
  ],
  "vote_id": "2024010",
  "vote_type": "YEA-AND-NAY",
  "year": 2024
}
```

### Response fields

| Field | Meaning |
|---|---|
| `bill_number` | Standardized identifier of the legislation voted on, such as HJRES98. |
| `result` | Official outcome of the roll call vote, such as Passed or Failed. |
| `question` | Procedural question being decided by the vote, such as On Passage or On the Motion. |
| `vote_type` | Clerk's classification of the vote mechanism, such as YEA-AND-NAY or RECORDED VOTE. |
| `totals.yea` | Total count of affirmative votes cast across all voting members. |
| `totals_by_party[].party` | Political party name corresponding to the aggregated vote counts in the group. |
| `members[].bioguide_id` | Unique Biographical Directory of the United States Congress alphanumeric ID for the representative. |
| `members[].vote` | Exact vote recorded by the member, such as Yea, Nay, Present, or Not Voting. |
| `returned_count` | Number of member vote records returned in the members array after applying filters. |

### Notes

- You must provide either the 'url' parameter (accepting URLs in clerk.house.gov/Votes/{year}{roll} or clerk.house.gov/evs/{year}/roll{roll}.xml format) or all three of 'congress', 'session_param', and 'roll'.
- Filtering by 'position' requires exact string matches matching the vote type: use 'Yea'/'Nay' for yea-and-nay votes and 'Aye'/'No' for recorded votes.
- To look up the voting record of an individual representative rather than the entire chamber, use [house-clerk/member-vote](/apis/house-clerk/member-vote).
- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/vote.json`](../../../catalog/models/house-clerk/vote.json) · Store page: https://www.sandbase.ai/model/house-clerk/vote
