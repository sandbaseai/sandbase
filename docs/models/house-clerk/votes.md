# House Clerk Votes API: pricing, parameters and code examples

`house-clerk/votes` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Finding roll call numbers (to pass to `vote` or `member_vote`) for a bill, a date range or a session; browsing what the House voted on.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/votes", "congress": 101, "session_param": 2}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/votes', {'congress': 101, 'session_param': 2})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/votes", {
  "congress": 101,
  "session_param": 2
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/votes", sandbase.Params{
	"congress": 101,
	"session_param": 2,
})
```

Same call via the path form: `POST /v1/api/house-clerk/votes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bill` | string |  | Only votes on bills whose number starts with this: HR1, H.R. 1, HJRES25, S2403, HRES212, HCONRES14 (spaces and dots are ignored). Prefix match on the Clerk's side: HR1 also matches HR1366.  |
| `page` | number |  | Page of 10 results, 1 by default. The output's continuation cursor is the next page number.  |
| `roll` | number |  | Only this roll call number.  |
| `congress` | number | yes | Congress number; the listing covers the 101st Congress onwards.  |
| `vote_type` | string |  | Vote type.  |
| `session_param` | number | yes | Session.  |

## Details

This API lists U.S. House of Representatives roll call votes for a specified Congress and session in reverse chronological order, 10 records per page. It requires the Congress number and session number, and it supports optional filtering by bill identifier, roll call number, or vote type. The response includes roll call metadata, the question considered, the final outcome, and overall vote tallies.

### Use cases

- Look up roll call numbers associated with a specific bill to fetch detailed breakdowns from [house-clerk/vote](/apis/house-clerk/vote).
- Audit the voting history and floor activity for a specific Congress and session.
- Track legislative passage rates by filtering votes by session and outcome result.
- Retrieve vote counts and official XML source links for historic House roll call records.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/votes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"congress": 101, "session_param": 2}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bill` | string | No | Only votes on bills whose number starts with this: HR1, H.R. 1, HJRES25, S2403, HRES212, HCONRES14 (spaces and dots are ignored). Prefix match on the Clerk's side: HR1 also matches HR1366. |
| `congress` | number | Yes | Congress number; the listing covers the 101st Congress onwards. |
| `page` | number | No | Page of 10 results, 1 by default. The output's continuation cursor is the next page number. |
| `roll` | number | No | Only this roll call number. |
| `session_param` | number | Yes | Session. |
| `vote_type` | string | No | Vote type. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "congress": 101,
  "filters": {
    "bill": null,
    "roll": null,
    "vote_type": null
  },
  "observed_at_ms": 1797167767003,
  "page": 1,
  "page_size": 10,
  "session": 2,
  "source_url": "https://clerk.house.gov/Votes/MemberVotes?Page=1&CongressNum=101&Session=2nd",
  "total_results": 536,
  "votes": [
    {
      "bill_number": "S. 280",
      "bill_url": "https://www.congress.gov/bill/101/S/280",
      "date": "1990-10-27",
      "datetime_text": "Oct 27, 1990, 11:59 PM",
      "description": "NIOBRARA RIVER DESIGNATION",
      "question": "SUSPEND THE RULES AND CONCUR IN S. ADTS. TO H. ADT",
      "result": "Failed",
      "roll": 536,
      "time": "11:59 PM",
      "totals": {
        "nay": 95,
        "not_voting": 181,
        "present": 0,
        "yea": 157
      },
      "vote_id": "1990536",
      "vote_type": "2/3 Recorded Vote",
      "vote_url": "https://clerk.house.gov/Votes/1990536",
      "xml_url": "https://clerk.house.gov/evs/1990/roll536.xml"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `total_results` | The total number of roll call votes matching the query parameters for the session. |
| `page` | The current page number of the paginated result set. |
| `votes[].roll` | The sequential roll call vote number within the specified Congress and session. |
| `votes[].bill_number` | The formatted bill or resolution identifier, such as 'S. 280' or 'H. R. 4793'. |
| `votes[].question` | The procedural motion or legislative question being voted on by the House. |
| `votes[].result` | The final outcome of the roll call vote, such as 'Passed' or 'Failed'. |
| `votes[].totals.yea` | The total count of Representatives who voted in favor. |
| `votes[].totals.nay` | The total count of Representatives who voted against. |
| `votes[].vote_type` | The voting rule or procedure used, such as '2/3 Yea-And-Nay' or '2/3 Recorded Vote'. |
| `votes[].xml_url` | The direct URL to the official raw XML record hosted by the House Clerk. |

### Notes

- Results are paginated at 10 items per page; increment the `page` parameter to navigate through the total results.
- The `bill` parameter performs a prefix match on the bill number (e.g., 'HR1' will also return 'HR1366' and 'HR1676'), requiring client-side filtering or exact `roll` numbers for specific legislation.
- Roll call numbers obtained from this endpoint can be passed to [house-clerk/vote](/apis/house-clerk/vote) or [house-clerk/member-vote](/apis/house-clerk/member-vote) to retrieve individual member voting records.
- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/votes.json`](../../../catalog/models/house-clerk/votes.json) · Store page: https://www.sandbase.ai/model/house-clerk/votes
