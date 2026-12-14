# House Clerk Member Votes API: pricing, parameters and code examples

`house-clerk/member-votes` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Listing how a current member has been voting recently.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member-votes", "bioguide_id": "O000172"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/member-votes', {'bioguide_id': 'O000172'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/member-votes", {
  "bioguide_id": "O000172"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/member-votes", sandbase.Params{
	"bioguide_id": "O000172",
})
```

Same call via the path form: `POST /v1/api/house-clerk/member-votes` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `page` | number |  | Page of 10 rows, 1 by default. The continuation cursor is the next page number.  |
| `bioguide_id` | string | yes | Bioguide ID (O000172) or a clerk.house.gov/Members/{id} URL.  |

## Details

Recent roll call votes of one sitting House member by Bioguide ID, newest first, 10 per page: date, roll call number, bill number, bill title, the member's vote and the result. Read from the Clerk's /Members/ViewRecentVotes partial; covers the current Congress only.

### When to use

Listing how a current member has been voting recently. For a specific historical roll call use `member_vote`.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/member-votes" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bioguide_id": "O000172"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bioguide_id` | string | Yes | Bioguide ID (O000172) or a clerk.house.gov/Members/{id} URL. |
| `page` | number | No | Page of 10 rows, 1 by default. The continuation cursor is the next page number. |

### Example response

Example response published by the data provider, trimmed: lists keep their first item and long strings are cut.

```json
{
  "bioguide_id": "O000172",
  "member_url": "https://clerk.house.gov/Members/O000172",
  "observed_at_ms": 1791767883052,
  "page": 1,
  "page_size": 10,
  "source_url": "https://clerk.house.gov/Members/ViewRecentVotes?memberID=O000172&Page=1",
  "votes": [
    {
      "bill_number": "S. 2403",
      "date": "2026-09-16",
      "result": "Passed",
      "roll": 314,
      "title": "Retire through Ownership Act",
      "vote": "Yea",
      "vote_id": "2026314",
      "vote_url": "https://clerk.house.gov/Votes/2026314",
      "xml_url": "https://clerk.house.gov/evs/2026/roll314.xml",
      "year": 2026
    }
  ]
}
```

### Notes

- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/member-votes.json`](../../../catalog/models/house-clerk/member-votes.json) · Store page: https://www.sandbase.ai/model/house-clerk/member-votes
