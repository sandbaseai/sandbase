# House Clerk Members API: pricing, parameters and code examples

`house-clerk/members` · data API · U.S. House Clerk · callable with one SandBase API key from curl, Python, TypeScript and Go.

**Price:** about $0.01 per call · **Modes:** sync

Finding a member's Bioguide ID by state or party, or enumerating a delegation.

## Pricing

- Depends on parameters ().

Formula: `output.data?.alexandria != nil ? 0.0 : (0.01)`

## Call it

Modes: sync (default `sync`). Only pass `mode` values listed here. The SDKs' `run()` waits for async results; `submit()` + `wait()` split the two steps.

**curl**

```bash
curl https://api.sandbase.ai/v1/run \
  -H "Authorization: Bearer $SANDBASE_API_KEY" -H 'Content-Type: application/json' \
  -d '{"model": "house-clerk/members"}'
```

**Python** ([sdk/python](../../../sdk/python))

```python
from sandbase import SandBase

result = SandBase().run('house-clerk/members', {})
print(result["outputs"])
```

**TypeScript** ([sdk/typescript](../../../sdk/typescript))

```ts
import { SandBase } from "@sandbaseai/sdk";

const result = await new SandBase().run("house-clerk/members", {});
console.log(result.outputs);
```

**Go** ([sdk/go](../../../sdk/go))

```go
c, _ := sandbase.NewClient("")
run, err := c.Run(ctx, "house-clerk/members", sandbase.Params{})
```

Same call via the path form: `POST /v1/api/house-clerk/members` with the body above minus `model`.

## Parameters

| name | type | required | description |
|---|---|---|---|
| `party` | string |  | Party.  |
| `state` | string |  | Two-letter state or territory postal code (NY, PR, DC). Pattern: ^[A-Za-z]{2}$.  |

## Details

This API returns the official roster of current U.S. House of Representatives members, delegates, resident commissioners, and vacant seats. It accepts optional filter parameters for political party and two-letter state or territory codes. Results include contact information, Capitol office locations, committee assignments, and Bioguide identifiers.

### Use cases

- Look up the Bioguide ID and contact details for all representatives in a specific state delegation.
- Filter active members by political party affiliation across the entire House.
- Monitor vacant House seats along with the recorded reasons and dates of departure.
- Extract committee and subcommittee assignments and leadership roles for sitting representatives.

### Request

```bash
curl -X POST "https://api.sandbase.ai/v1/api/house-clerk/members" \
  -H "Authorization: Bearer $SANDBASE_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

The result is returned in `outputs[0].data`.

### Parameters

| Name | Type | Required | Description |
|---|---|---|---|
| `party` | string | No | Party. |
| `state` | string | No | Two-letter state or territory postal code (NY, PR, DC). Pattern: ^[A-Za-z]{2}$. |

### Example response

Real response for the request above, trimmed: lists keep their first item and long strings are cut.

```json
{
  "congress": 119,
  "count": 438,
  "filters": {
    "party": null,
    "state": null
  },
  "members": [
    {
      "bioguide_id": "B001323",
      "caucus": "R",
      "committees": [
        {
          "code": "II00",
          "kind": "committee",
          "leadership": null,
          "name": "Committee on Natural Resources",
          "rank": 22
        }
      ],
      "district": "At Large",
      "district_number": 0,
      "elected_date": "2024-11-05",
      "first_name": "Nicholas",
      "formal_name": "Mr. Begich",
      "hometown": "Chugiak",
      "last_name": "Begich",
      "member_url": "https://clerk.house.gov/Members/B001323",
      "middle_name": "J.",
      "name": "Nicholas J. Begich III",
      "office": "153 CHOB",
      "party": "R",
      "phone": "(202) 225-5765",
      "prior_congress": 0,
      "sort_name": "BEGICH,NICHOLAS",
      "state": "AK",
      "state_district": "AK00",
      "state_name": "Alaska",
      "suffix": "III",
      "sworn_date": "2025-01-03"
    }
  ],
  "observed_at_ms": 1797167765402,
  "publish_date": "December 3, 2026",
  "session": 2,
  "source_url": "https://clerk.house.gov/xml/lists/MemberData.xml",
  "vacancies": [
    {
      "district": "34th",
      "note": "Vacancy due to the resignation of Jimmy Gomez, December 3, 2026.",
      "state": "CA"
    }
  ]
}
```

### Response fields

| Field | Meaning |
|---|---|
| `congress` | The current numerical session number of the United States Congress. |
| `count` | The total number of member records returned in the response array. |
| `members[].bioguide_id` | The unique alphanumeric identifier assigned to the member in the Biographical Directory of the United States Congress. |
| `members[].state_district` | The concatenated two-letter postal code and two-digit district number representing the member's seat. |
| `members[].office` | The member's Capitol office room number and House Office Building code. |
| `members[].sworn_date` | The date the representative was sworn into office, formatted as YYYY-MM-DD. |
| `members[].committees[].code` | The House Clerk committee or subcommittee identifier code. |
| `members[].committees[].rank` | The numerical seniority rank of the member within the assigned committee or subcommittee. |
| `vacancies[].note` | A text explanation describing the cause and date of the vacant seat. |

### Notes

- The `state` parameter requires a two-letter case-insensitive postal code matching `^[A-Za-z]{2}$`.
- When looking up detailed information for a single representative by Bioguide ID, use the [house-clerk/member](/apis/house-clerk/member) endpoint.
- Vacant seats are reported separately in the `vacancies` list rather than within the `members` array.
- Data comes from House Clerk and is returned as the source publishes it.

### Pricing

$0.01 per successful call. Failed calls are not charged.

---
Machine-readable: [`catalog/models/house-clerk/members.json`](../../../catalog/models/house-clerk/members.json) · Store page: https://www.sandbase.ai/model/house-clerk/members
