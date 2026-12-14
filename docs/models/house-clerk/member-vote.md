# House Clerk Member Vote API: pricing, parameters and code examples

`house-clerk/member-vote` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Answering 'how did member X vote on roll call N of session S of the Cth Congress'.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member-vote", "bioguide_id": "O000172", "congress": 101, "roll": 10, "session_param": 2}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/member-vote', {'bioguide_id': 'O000172', 'congress': 101, 'roll': 10, 'session_param': 2})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/member-vote", {
  "bioguide_id": "O000172",
  "congress": 101,
  "roll": 10,
  "session_param": 2
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/member-vote", sandbase.Params{
	"bioguide_id": "O000172",
	"congress": 101,
	"roll": 10,
	"session_param": 2,
})
```

Same call via the path form: `POST /v1/api/house-clerk/member-vote` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `roll` | number | yes | Roll.  |
| `congress` | number | yes | Congress.  |
| `bioguide_id` | string | yes | Biographical Directory of Congress ID, e.g. O000172 (case-insensitive). Pattern: ^[A-Za-z][0-9]{6}$.  |
| `session_param` | number | yes | Session.  |

## Details

How one House member, identified by Bioguide ID, voted on a given roll call (congress, session, roll call number), with the vote's question, legislation, type, result, date and totals. Read from the same roll call XML as `vote`.

### When to use

Answering 'how did member X vote on roll call N of session S of the Cth Congress'.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/member-vote" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bioguide_id": "O000172", "congress": 101, "roll": 10, "session_param": 2}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bioguide_id` | string | Yes | Biographical Directory of Congress ID, e.g. O000172 (case-insensitive). Pattern: ^[A-Za-z][0-9]{6}$. |
| `congress` | number | Yes | Congress. |
| `roll` | number | Yes | Roll. |
| `session_param` | number | Yes | Session. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bill_number": "HR1",
  "congress": 119,
  "date": "2025-05-22",
  "description": "One Big Beautiful Act",
  "legis_num": "H R 1",
  "member": {
    "bioguide_id": "O000172",
    "member_url": "https://clerk.house.gov/Members/O000172",
    "name": "Ocasio-Cortez",
    "party": "D",
    "role": "legislator",
    "sort_name": "Ocasio-Cortez",
    "state": "NY",
    "vote": "Nay"
  },
  "observed_at_ms": 1791767769539,
  "page_url": "https://clerk.house.gov/Votes/2025145",
  "question": "On Passage",
  "result": "Passed",
  "roll": 145,
  "session": 1,
  "source_url": "https://clerk.house.gov/evs/2025/roll145.xml",
  "time": "6:54 AM",
  "totals": {
    "nay": 214,
    "not_voting": 2,
    "present": 1,
    "yea": 215
  },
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
Machine-readable: [`catalog/models/house-clerk/member-vote.json`](../../../catalog/models/house-clerk/member-vote.json) · Store page: https://www.sandbase.ai/model/house-clerk/member-vote
