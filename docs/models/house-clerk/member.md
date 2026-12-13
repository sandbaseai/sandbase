# House Clerk Member API: pricing, parameters and code examples

`house-clerk/member` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** $0.01 per call · **Modes:** sync

You have a Bioguide ID (from `vote`, `member_vote` or a congress.gov URL) and want the member's current profile.

## Pricing

- **$0.01 per call** (USD)

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/member", "bioguide_id": "O000172"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/member', {'bioguide_id': 'O000172'})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/member", {
  "bioguide_id": "O000172"
});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/member", sandbase.Params{
	"bioguide_id": "O000172",
})
```

Same call via the path form: `POST /v1/api/house-clerk/member` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `bioguide_id` | string | yes | Bioguide ID (O000172) or a clerk.house.gov/Members/{id} URL.  |

## Details

One current House member by Bioguide ID from the Clerk's MemberData.xml roster: names, party, state, district, hometown, office, phone, elected and sworn dates, and committee assignments with rank and leadership.

### When to use

You have a Bioguide ID (from `vote`, `member_vote` or a congress.gov URL) and want the member's current profile. Former members are not covered.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/member" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"bioguide_id": "O000172"}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `bioguide_id` | string | Yes | Bioguide ID (O000172) or a clerk.house.gov/Members/{id} URL. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "congress": 119,
  "member": {
    "bioguide_id": "O000172",
    "caucus": "D",
    "committees": [
      {
        "code": "IF00",
        "kind": "committee",
        "leadership": null,
        "name": "Committee on Energy and Commerce",
        "rank": 18
      }
    ],
    "district": "14th",
    "district_number": 14,
    "elected_date": "2024-11-05",
    "first_name": "Alexandria",
    "formal_name": "Ms. Ocasio-Cortez",
    "hometown": "East Elmhurst",
    "last_name": "Ocasio-Cortez",
    "member_url": "https://clerk.house.gov/Members/O000172",
    "middle_name": null,
    "name": "Alexandria Ocasio-Cortez",
    "office": "250 CHOB",
    "party": "D",
    "phone": "(202) 225-3965",
    "prior_congress": 118,
    "sort_name": "OCASIOCORTEZ,ALEXANDRIA",
    "state": "NY",
    "state_district": "NY14",
    "state_name": "New York",
    "suffix": null,
    "sworn_date": "2025-01-03"
  },
  "observed_at_ms": 1797167765513,
  "publish_date": "December 3, 2026",
  "session": 2,
  "source_url": "https://clerk.house.gov/xml/lists/MemberData.xml"
}
```

### Notes

- Data comes from House Clerk through Firecrawl Alexandria and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/member.json`](../../../catalog/models/house-clerk/member.json) · Store page: https://www.sandbase.ai/model/house-clerk/member
