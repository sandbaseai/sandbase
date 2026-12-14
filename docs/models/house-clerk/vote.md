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

One House roll call vote by congress, session and roll call number: question, legislation, type, result, date and time, totals by party and overall, and each member's recorded position keyed by Bioguide ID (optionally filtered by state, party or position). Read from the Clerk's roll call XML at /evs/{year}/roll{nnn}.xml; the year is derived from congress and session and cross-checked against the document.

### When to use

You know the congress, session and roll call number (for example from `votes` or from a clerk.house.gov/Votes/{year}{roll} URL) and want the full result with member positions. Use `member_vote` for a single member.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/vote" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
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

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "amendment_author": null,
  "amendment_num": null,
  "bill_number": "HR1",
  "chamber": "U.S. House of Representatives",
  "congress": 119,
  "date": "2025-05-22",
  "date_text": "22-May-2025",
  "description": "One Big Beautiful Act",
  "filters": {
    "party": null,
    "position": null,
    "state": "NY"
  },
  "legis_num": "H R 1",
  "majority": "R",
  "member_count": 432,
  "members": [
    {
      "bioguide_id": "C001067",
      "member_url": "https://clerk.house.gov/Members/C001067",
      "name": "Clarke (NY)",
      "party": "D",
      "role": "legislator",
      "sort_name": "Clarke (NY)",
      "state": "NY",
      "vote": "Nay"
    }
  ],
  "observed_at_ms": 1791767761158,
  "page_url": "https://clerk.house.gov/Votes/2025145",
  "question": "On Passage",
  "result": "Passed",
  "returned_count": 26,
  "roll": 145,
  "session": 1,
  "source_url": "https://clerk.house.gov/evs/2025/roll145.xml",
  "time": "6:54 AM",
  "time_etz": "06:54",
  "totals": {
    "nay": 214,
    "not_voting": 2,
    "present": 1,
    "yea": 215
  },
  "totals_by_party": [
    {
      "nay": 2,
      "not_voting": 2,
      "party": "Republican",
      "present": 1,
      "yea": 215
    }
  ],
  "vote_id": "2025145",
  "vote_type": "YEA-AND-NAY",
  "year": 2025
}
```

### Notes

- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/vote.json`](../../../catalog/models/house-clerk/vote.json) · Store page: https://www.sandbase.ai/model/house-clerk/vote
